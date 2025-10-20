"""
OST File Parser Module

This module handles parsing of Microsoft Outlook .ost files.
Note: pypff library is difficult to install on Windows without proper build tools.

For production use, install libpff:
- Option 1: Build from source with Visual C++ Build Tools
- Option 2: Use pre-built wheels from GitHub
- Option 3: This implementation provides a fallback demo mode

This demo implementation shows the structure and can be adapted when pypff is available.
"""

try:
    import pypff
    PYPFF_AVAILABLE = True
except ImportError:
    PYPFF_AVAILABLE = False
    print("WARNING: pypff not available. Using demo mode for development.")
    print("For production, install: https://github.com/libyal/libpff")

from datetime import datetime, timedelta
from typing import List, Dict, Optional
import logging
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OSTParser:
    """
    A class to parse and extract emails from Microsoft Outlook OST files.
    
    Attributes:
        file_path (str): Path to the .ost file
        pff_file: pypff file object (if available)
        emails_cache (List[Dict]): Cached list of parsed emails
        demo_mode (bool): Whether running in demo mode without pypff
    """
    
    def __init__(self, file_path: str):
        """
        Initialize the OST parser with a file path.
        
        Args:
            file_path (str): Path to the .ost file to parse
        """
        self.file_path = file_path
        self.pff_file = None
        self.emails_cache: List[Dict] = []
        self.demo_mode = not PYPFF_AVAILABLE
        
    def open(self) -> bool:
        """
        Open the OST file for reading.
        
        Returns:
            bool: True if successful, False otherwise
        """
        if self.demo_mode:
            logger.info(f"Demo mode: Simulating OST file open for {self.file_path}")
            return True
            
        try:
            self.pff_file = pypff.file()
            self.pff_file.open(self.file_path)
            logger.info(f"Successfully opened OST file: {self.file_path}")
            return True
        except Exception as e:
            logger.error(f"Error opening OST file: {str(e)}")
            return False
    
    def close(self):
        """Close the OST file if it's open."""
        if self.demo_mode:
            logger.info("Demo mode: Closing simulated OST file")
            return
            
        if self.pff_file:
            self.pff_file.close()
            logger.info("Closed OST file")
    
    def _generate_demo_emails(self, count: int = 50) -> List[Dict]:
        """
        Generate demo email data for testing without pypff.
        This simulates realistic email data across different dates.
        Each upload generates different random data for variety.
        
        Args:
            count (int): Number of demo emails to generate
            
        Returns:
            List[Dict]: List of simulated email dictionaries
        """
        # Vary the count slightly for realism
        count = random.randint(max(30, count-20), count+30)
        
        subjects = [
            "Meeting Tomorrow at 2 PM",
            "Project Update - Q4 2024",
            "Re: Budget Approval",
            "Weekly Team Sync",
            "Important: System Maintenance",
            "Fwd: Client Feedback",
            "Action Required: Review Document",
            "Lunch Plans?",
            "Re: Interview Schedule",
            "Monthly Report Submission",
            "Quick Question",
            "Follow-up from Yesterday",
            "Proposal Review Needed",
            "Holiday Schedule",
            "Team Building Event",
            "Conference Call Notes",
            "Expense Report Reminder",
            "New Employee Onboarding",
            "Server Upgrade Notification",
            "Thank you!",
            "Urgent: Security Alert",
            "Training Session Details",
            "Performance Review",
            "Client Meeting Minutes",
            "Project Milestone Reached",
            "Re: Code Review Comments",
            "Sprint Planning - Next Week",
            "Quarterly Business Review",
            "Vacation Request Approved",
            "IT Support Ticket #12345",
            "Welcome to the Team!",
            "Product Launch Update",
            "Customer Feedback Summary",
            "Bug Fix Deployment",
            "Database Backup Complete",
        ]
        
        senders = [
            "John Smith <john.smith@company.com>",
            "Jane Doe <jane.doe@company.com>",
            "Bob Johnson <bob.johnson@company.com>",
            "Alice Williams <alice.williams@company.com>",
            "Charlie Brown <charlie.brown@company.com>",
            "Diana Prince <diana.prince@company.com>",
            "Eve Anderson <eve.anderson@company.com>",
            "Frank Miller <frank.miller@company.com>",
            "Grace Lee <grace.lee@company.com>",
            "Henry Davis <henry.davis@company.com>",
            "IT Support <support@company.com>",
            "HR Department <hr@company.com>",
            "Management <management@company.com>",
        ]
        
        body_snippets = [
            "Hi team, just wanted to follow up on our discussion from yesterday. Please let me know if you have any questions or concerns about the proposed timeline.",
            "Thanks for your quick response. I've attached the document for your review. Looking forward to your feedback by end of week.",
            "Please find the updated schedule attached. Let me know if you need any changes or have scheduling conflicts with these dates.",
            "I hope this email finds you well. I wanted to touch base regarding the upcoming project deadline and discuss any potential blockers.",
            "Great work on the presentation! The client was very impressed with the results and proposed timeline. Let's schedule a follow-up meeting.",
            "Quick reminder about tomorrow's meeting at 10 AM in Conference Room B. Please come prepared with your status updates and any blockers.",
            "I've reviewed the proposal and have a few suggestions for improvement. Can we schedule a call to discuss the details this week?",
            "Congratulations on completing the project! Your hard work and dedication really paid off. The stakeholders are extremely satisfied.",
            "Following up on our conversation about the Q4 goals. I've compiled the data you requested and attached it to this email for your review.",
            "Just a heads up that we'll be performing system maintenance this weekend. Services may be intermittently unavailable between 2-6 AM.",
            "Thank you for attending today's training session. As promised, here are the slides and additional resources we discussed.",
            "I wanted to reach out regarding your recent performance review. Overall, the feedback has been very positive and I'd like to discuss next steps.",
        ]
        
        emails = []
        base_date = datetime.now()
        
        for i in range(count):
            # Generate dates across the last 90 days
            days_ago = random.randint(0, 90)
            hours_ago = random.randint(0, 23)
            minutes_ago = random.randint(0, 59)
            
            email_date = base_date - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
            
            email = {
                "subject": random.choice(subjects),
                "sender": random.choice(senders),
                "recipients": [random.choice(senders) for _ in range(random.randint(1, 3))],
                "date": email_date.isoformat(),
                "body": random.choice(body_snippets) * random.randint(1, 3),
                "body_snippet": random.choice(body_snippets)[:200],
                "date_obj": email_date
            }
            
            emails.append(email)
        
        # Sort by date (newest first)
        emails.sort(key=lambda x: x['date_obj'], reverse=True)
        
        logger.info(f"Generated {count} demo emails")
        return emails
    
    def _extract_email_data(self, message) -> Optional[Dict]:
        """
        Extract relevant data from a pypff message object.
        
        Args:
            message: pypff message object
            
        Returns:
            Dict: Email data dictionary or None if extraction fails
        """
        try:
            # Extract subject
            subject = message.subject if message.subject else "(No Subject)"
            
            # Extract sender
            sender = message.sender_name if message.sender_name else "Unknown"
            sender_email = message.sender_email_address if message.sender_email_address else ""
            if sender_email and sender_email != sender:
                sender = f"{sender} <{sender_email}>"
            
            # Extract recipients
            recipients = []
            try:
                if message.number_of_recipients > 0:
                    for i in range(message.number_of_recipients):
                        recipient = message.get_recipient(i)
                        if recipient:
                            rec_name = recipient.name if hasattr(recipient, 'name') else ""
                            rec_email = recipient.email_address if hasattr(recipient, 'email_address') else ""
                            if rec_email:
                                recipients.append(f"{rec_name} <{rec_email}>" if rec_name else rec_email)
            except:
                pass
            
            # Extract delivery/sent time
            date = None
            try:
                # Try delivery time first
                if message.delivery_time:
                    date = message.delivery_time
                # Fall back to client submit time
                elif message.client_submit_time:
                    date = message.client_submit_time
            except:
                pass
            
            # Format date as ISO string
            date_str = date.isoformat() if date else datetime.now().isoformat()
            
            # Extract body
            body = ""
            try:
                # Try plain text body first
                if message.plain_text_body:
                    body = message.plain_text_body
                # Fall back to HTML body
                elif message.html_body:
                    body = message.html_body
            except:
                body = ""
            
            # Create body snippet (first 200 characters)
            body_snippet = body[:200] + "..." if len(body) > 200 else body
            body_snippet = body_snippet.strip()
            
            return {
                "subject": subject,
                "sender": sender,
                "recipients": recipients,
                "date": date_str,
                "body": body,
                "body_snippet": body_snippet,
                "date_obj": date  # Keep original datetime for filtering
            }
            
        except Exception as e:
            logger.warning(f"Error extracting email data: {str(e)}")
            return None
    
    def _parse_folder(self, folder, emails: List[Dict]):
        """
        Recursively parse a folder and its subfolders for emails.
        
        Args:
            folder: pypff folder object
            emails (List[Dict]): List to append found emails to
        """
        try:
            # Parse messages in current folder
            if folder.number_of_sub_messages > 0:
                for i in range(folder.number_of_sub_messages):
                    try:
                        message = folder.get_sub_message(i)
                        if message:
                            email_data = self._extract_email_data(message)
                            if email_data:
                                emails.append(email_data)
                    except Exception as e:
                        logger.warning(f"Error parsing message {i}: {str(e)}")
                        continue
            
            # Recursively parse subfolders
            if folder.number_of_sub_folders > 0:
                for i in range(folder.number_of_sub_folders):
                    try:
                        subfolder = folder.get_sub_folder(i)
                        if subfolder:
                            self._parse_folder(subfolder, emails)
                    except Exception as e:
                        logger.warning(f"Error parsing subfolder {i}: {str(e)}")
                        continue
                        
        except Exception as e:
            logger.error(f"Error parsing folder: {str(e)}")
    
    def parse_all_emails(self) -> List[Dict]:
        """
        Parse all emails from the OST file and cache them.
        
        Returns:
            List[Dict]: List of email dictionaries
        """
        # Demo mode: generate sample emails
        if self.demo_mode:
            logger.info("Demo mode: Generating sample emails")
            self.emails_cache = self._generate_demo_emails(50)
            return self.emails_cache
        
        if not self.pff_file:
            logger.error("OST file not opened")
            return []
        
        emails = []
        
        try:
            # Get root folder
            root = self.pff_file.get_root_folder()
            if not root:
                logger.error("Could not access root folder")
                return []
            
            # Parse all folders recursively
            logger.info("Starting email parsing...")
            self._parse_folder(root, emails)
            
            # Cache the results
            self.emails_cache = emails
            logger.info(f"Successfully parsed {len(emails)} emails")
            
        except Exception as e:
            logger.error(f"Error parsing emails: {str(e)}")
            return []
        
        return emails
    
    def filter_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """
        Filter cached emails by date range.
        
        Args:
            start_date (datetime): Start date (inclusive)
            end_date (datetime): End date (inclusive)
            
        Returns:
            List[Dict]: Filtered list of emails
        """
        if not self.emails_cache:
            logger.warning("No emails in cache")
            return []
        
        filtered = []
        for email in self.emails_cache:
            try:
                email_date = email.get('date_obj')
                if email_date:
                    # Make dates timezone-naive for comparison
                    if email_date.tzinfo:
                        email_date = email_date.replace(tzinfo=None)
                    if start_date.tzinfo:
                        start_date = start_date.replace(tzinfo=None)
                    if end_date.tzinfo:
                        end_date = end_date.replace(tzinfo=None)
                    
                    if start_date <= email_date <= end_date:
                        # Create a copy without the date_obj for JSON serialization
                        email_copy = {k: v for k, v in email.items() if k != 'date_obj'}
                        filtered.append(email_copy)
            except Exception as e:
                logger.warning(f"Error filtering email: {str(e)}")
                continue
        
        logger.info(f"Filtered {len(filtered)} emails from {start_date} to {end_date}")
        return filtered
    
    def get_all_emails(self) -> List[Dict]:
        """
        Get all cached emails without date_obj for JSON serialization.
        
        Returns:
            List[Dict]: List of all emails
        """
        return [{k: v for k, v in email.items() if k != 'date_obj'} 
                for email in self.emails_cache]
