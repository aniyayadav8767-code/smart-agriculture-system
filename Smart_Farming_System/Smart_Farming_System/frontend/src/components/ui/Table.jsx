import React from 'react';

export default function Table({ 
  headers = [], 
  children,
  className = '' 
}) {
  return (
    <div className={`overflow-x-auto w-full border border-slate-200 dark:border-slate-700 rounded-2xl ${className}`}>
      <table className="w-full text-left border-collapse bg-white dark:bg-slate-800">
        <thead>
          <tr className="bg-slate-50 dark:bg-slate-750/30 border-b border-slate-200 dark:border-slate-700">
            {headers.map((h, idx) => (
              <th 
                key={idx} 
                className="px-6 py-4 text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider select-none"
              >
                {h}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100 dark:divide-slate-700/50">
          {children}
        </tbody>
      </table>
    </div>
  );
}
