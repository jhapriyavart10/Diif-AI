function EmailList({ emails }) {
  const formatDate = (dateString) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
      });
    } catch {
      return dateString;
    }
  };

  return (
    <div className="bg-white/80 backdrop-blur-xl rounded-2xl shadow-2xl overflow-hidden border border-gray-200">
      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gradient-to-r from-slate-50 to-slate-100">
            <tr>
              <th
                scope="col"
                className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-wider"
              >
                Subject
              </th>
              <th
                scope="col"
                className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-wider"
              >
                Sender
              </th>
              <th
                scope="col"
                className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-wider"
              >
                Date
              </th>
              <th
                scope="col"
                className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-wider"
              >
                Preview
              </th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-100">
            {emails.map((email, index) => (
              <tr key={index} className="hover:bg-gradient-to-r hover:from-slate-50 hover:to-gray-50 transition-all duration-150 cursor-pointer group">
                <td className="px-6 py-4">
                  <div className="flex items-center">
                    <div className="flex-shrink-0 h-10 w-10 flex items-center justify-center rounded-xl bg-gradient-to-br from-slate-100 to-slate-200 group-hover:from-slate-200 group-hover:to-slate-300 transition-all shadow-sm">
                      <svg
                        className="h-5 w-5 text-slate-700"
                        fill="none"
                        viewBox="0 0 24 24"
                        stroke="currentColor"
                      >
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"
                        />
                      </svg>
                    </div>
                    <div className="ml-4">
                      <div className="text-sm font-bold text-gray-900 line-clamp-2 group-hover:text-slate-900 transition-colors">
                        {email.subject || '(No Subject)'}
                      </div>
                    </div>
                  </div>
                </td>
                <td className="px-6 py-4">
                  <div className="inline-flex items-center px-3 py-1.5 rounded-full bg-slate-100 group-hover:bg-slate-200 transition-all shadow-sm border border-slate-200">
                    <span className="text-sm font-bold text-slate-700 group-hover:text-slate-900">{email.sender || 'Unknown'}</span>
                  </div>
                  {email.recipients && email.recipients.length > 0 && (
                    <div className="text-xs font-medium text-gray-500 mt-2 group-hover:text-slate-700 transition-colors">
                      To: {email.recipients.slice(0, 2).join(', ')}
                      {email.recipients.length > 2 && ` +${email.recipients.length - 2} more`}
                    </div>
                  )}
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <div className="text-sm font-semibold text-gray-700 group-hover:text-slate-900 transition-colors">{formatDate(email.date)}</div>
                </td>
                <td className="px-6 py-4">
                  <div className="text-sm text-gray-600 line-clamp-2 group-hover:text-gray-700 transition-colors">
                    {email.body_snippet || '(No content)'}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {emails.length === 0 && (
        <div className="text-center py-16 bg-gradient-to-br from-slate-50 to-gray-50">
          <div className="inline-flex items-center justify-center h-20 w-20 rounded-2xl bg-gradient-to-br from-slate-200 to-slate-300 mb-5 shadow-lg">
            <svg
              className="h-10 w-10 text-slate-700"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"
              />
            </svg>
          </div>
          <h3 className="text-lg font-bold text-gray-900 mb-2">No emails found</h3>
          <p className="text-base text-gray-600 font-medium">
            Try adjusting your search criteria or date range.
          </p>
        </div>
      )}
    </div>
  );
}

export default EmailList;
