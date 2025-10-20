function SearchBar({ searchQuery, onSearchChange, totalResults }) {
  return (
    <div className="bg-white/80 backdrop-blur-xl rounded-2xl shadow-2xl p-6 border border-gray-200">
      <div className="flex items-center space-x-3 mb-5">
        <div className="bg-gradient-to-br from-slate-600 to-slate-800 p-2.5 rounded-xl shadow-lg">
          <svg className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
        </div>
        <h2 className="text-xl font-bold bg-gradient-to-r from-slate-700 to-slate-900 bg-clip-text text-transparent">
          Search & Filter
        </h2>
      </div>
      
      <div className="flex items-center space-x-3">
        <div className="flex-1 relative">
          <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
            <svg
              className="h-6 w-6 text-gray-400"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
              />
            </svg>
          </div>
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Filter by subject or sender..."
            className="block w-full pl-12 pr-3 py-3 border-2 border-gray-200 rounded-xl leading-5 bg-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:border-transparent transition-all duration-200 shadow-sm hover:shadow-md text-base font-medium text-gray-700"
          />
        </div>
        
        {searchQuery && (
          <button
            onClick={() => onSearchChange('')}
            className="px-5 py-3 text-base font-bold text-gray-700 hover:text-slate-900 hover:bg-slate-50 rounded-xl transition-all duration-200 shadow-sm hover:shadow-md"
          >
            Clear
          </button>
        )}
      </div>
      
      <div className="mt-4 flex items-center justify-between">
        <div className="text-sm font-semibold text-gray-600">
          <span className="inline-flex items-center px-3 py-1 rounded-full bg-slate-100 text-slate-800 border border-slate-200">
            {totalResults} {totalResults === 1 ? 'email' : 'emails'} found
          </span>
        </div>
        {searchQuery && (
          <span className="inline-flex items-center px-3 py-1 rounded-full text-xs font-bold bg-amber-50 text-amber-900 border border-amber-200">
            <svg className="h-3 w-3 mr-1" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clipRule="evenodd" />
            </svg>
            Filtered
          </span>
        )}
      </div>
    </div>
  );
}

export default SearchBar;
