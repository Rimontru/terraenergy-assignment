import React from 'react';

const ArticleCard = ({ article }) => {
  // Format date if available
  const formattedDate = article.published_at 
    ? new Date(article.published_at).toLocaleDateString()
    : 'Unknown Date';

  return (
    <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow duration-300 border border-gray-100 flex flex-col h-full">
      <div className="p-6 flex flex-col flex-grow">
        
        {/* Header section with title and date */}
        <div className="mb-4">
          <div className="text-xs text-gray-500 mb-1">{formattedDate}</div>
          <a 
            href={article.url} 
            target="_blank" 
            rel="noopener noreferrer"
            className="text-xl font-bold text-gray-900 hover:text-blue-600 transition-colors line-clamp-2"
          >
            {article.title}
          </a>
        </div>

        {/* Summary section */}
        <div className="text-gray-600 text-sm mb-6 flex-grow line-clamp-3">
          {article.summary || 'No summary available.'}
        </div>

        {/* AI Insight section */}
        <div className="mt-auto pt-4 border-t border-gray-100">
          <div className="flex items-start">
            <div className="flex-shrink-0 mt-0.5">
              <span className="inline-flex items-center justify-center h-6 w-6 rounded-full bg-blue-100 text-blue-600">
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
                </svg>
              </span>
            </div>
            <div className="ml-3">
              <h4 className="text-xs font-semibold text-gray-900 uppercase tracking-wider">AI Insight</h4>
              <p className="mt-1 text-sm text-gray-700 italic">
                {article.insight || 'No insight generated.'}
              </p>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
};

export default ArticleCard;
