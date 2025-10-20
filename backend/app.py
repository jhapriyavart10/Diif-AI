"""
Flask REST API for OST Email Viewer

This module provides a REST API for uploading OST files and querying emails
by date range. Emails are cached in memory for fast retrieval.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import logging
from ost_parser import OSTParser, PYPFF_AVAILABLE

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Log pypff status
if not PYPFF_AVAILABLE:
    logger.warning("="*60)
    logger.warning("DEMO MODE: pypff library not available")
    logger.warning("The app will use simulated email data for demonstration")
    logger.warning("To use real OST files, install: pip install libpff-python")
    logger.warning("="*60)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'ost'}
MAX_FILE_SIZE = 500 * 1024 * 1024  # 500 MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Global parser instance for caching
current_parser: OSTParser = None
current_filename: str = None


def allowed_file(filename: str) -> bool:
    """
    Check if the uploaded file has an allowed extension.
    
    Args:
        filename (str): Name of the file
        
    Returns:
        bool: True if extension is allowed, False otherwise
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint.
    
    Returns:
        JSON: Status message
    """
    return jsonify({
        "status": "healthy",
        "message": "OST Email Viewer API is running"
    }), 200


@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Upload an OST file and parse all emails.
    
    Expected:
        - multipart/form-data with 'file' field
        
    Returns:
        JSON: Success message with file info and email count
        
    Error Codes:
        400: No file provided or invalid file type
        500: Error processing file
    """
    global current_parser, current_filename
    
    # Check if file is in request
    if 'file' not in request.files:
        logger.warning("No file part in request")
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    
    # Check if file was selected
    if file.filename == '':
        logger.warning("Empty filename")
        return jsonify({"error": "No file selected"}), 400
    
    # Validate file type
    if not allowed_file(file.filename):
        logger.warning(f"Invalid file type: {file.filename}")
        return jsonify({"error": "Invalid file type. Only .ost files are allowed"}), 400
    
    try:
        # Secure the filename
        filename = secure_filename(file.filename)
        
        # Ensure upload directory exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        # Save the file
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        logger.info(f"File saved: {filepath}")
        
        # Close previous parser if exists
        if current_parser:
            current_parser.close()
        
        # Parse the OST file
        logger.info("Initializing OST parser...")
        parser = OSTParser(filepath)
        
        if not parser.open():
            return jsonify({"error": "Failed to open OST file. File may be corrupted or invalid."}), 500
        
        # Parse all emails
        logger.info("Parsing emails from OST file...")
        emails = parser.parse_all_emails()
        
        if len(emails) == 0:
            logger.warning("No emails found in OST file")
            return jsonify({
                "message": "File uploaded but no emails found",
                "filename": filename,
                "total_emails": 0
            }), 200
        
        # Cache the parser for subsequent queries
        current_parser = parser
        current_filename = filename
        
        logger.info(f"Successfully processed {len(emails)} emails")
        
        response_data = {
            "message": "File uploaded successfully",
            "filename": filename,
            "total_emails": len(emails)
        }
        
        # Add demo mode indicator if applicable
        if not PYPFF_AVAILABLE:
            response_data["demo_mode"] = True
            response_data["message"] = "Demo mode: Using simulated email data (pypff not available)"
        
        return jsonify(response_data), 200
        
    except Exception as e:
        logger.error(f"Error processing file: {str(e)}")
        return jsonify({"error": f"Error processing file: {str(e)}"}), 500


@app.route('/emails', methods=['GET'])
def get_emails():
    """
    Get emails filtered by date range.
    
    Query Parameters:
        start (str): Start date in YYYY-MM-DD format
        end (str): End date in YYYY-MM-DD format
        
    Returns:
        JSON: List of filtered emails
        
    Error Codes:
        400: Invalid date format or missing parameters
        404: No file uploaded yet
        500: Error processing request
    """
    global current_parser
    
    # Check if a file has been uploaded
    if not current_parser:
        logger.warning("No file uploaded yet")
        return jsonify({"error": "No file uploaded yet. Please upload an OST file first."}), 404
    
    # Get query parameters
    start_date_str = request.args.get('start')
    end_date_str = request.args.get('end')
    
    # Validate parameters
    if not start_date_str or not end_date_str:
        return jsonify({"error": "Both 'start' and 'end' date parameters are required"}), 400
    
    try:
        # Parse dates
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
        
        # Set end date to end of day (23:59:59)
        end_date = end_date.replace(hour=23, minute=59, second=59)
        
        # Validate date range
        if start_date > end_date:
            return jsonify({"error": "Start date must be before or equal to end date"}), 400
        
        logger.info(f"Filtering emails from {start_date} to {end_date}")
        
        # Filter emails by date range
        filtered_emails = current_parser.filter_by_date_range(start_date, end_date)
        
        return jsonify({
            "emails": filtered_emails,
            "total": len(filtered_emails),
            "start_date": start_date_str,
            "end_date": end_date_str
        }), 200
        
    except ValueError as e:
        logger.error(f"Invalid date format: {str(e)}")
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD format"}), 400
    except Exception as e:
        logger.error(f"Error filtering emails: {str(e)}")
        return jsonify({"error": f"Error processing request: {str(e)}"}), 500


@app.route('/status', methods=['GET'])
def get_status():
    """
    Get current status of the application.
    
    Returns:
        JSON: Current file info and email count
    """
    global current_parser, current_filename
    
    if not current_parser:
        return jsonify({
            "file_uploaded": False,
            "message": "No file uploaded yet"
        }), 200
    
    return jsonify({
        "file_uploaded": True,
        "filename": current_filename,
        "total_emails": len(current_parser.emails_cache)
    }), 200


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file size limit exceeded."""
    return jsonify({"error": "File too large. Maximum size is 500 MB"}), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle internal server errors."""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500


def cleanup():
    """Cleanup function to close parser on shutdown."""
    global current_parser
    if current_parser:
        current_parser.close()
        logger.info("Cleaned up resources")


# Register cleanup on shutdown
import atexit
atexit.register(cleanup)


if __name__ == '__main__':
    # Ensure upload directory exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    logger.info("Starting Flask server...")
    logger.info("Server will run on http://localhost:5000")
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)
