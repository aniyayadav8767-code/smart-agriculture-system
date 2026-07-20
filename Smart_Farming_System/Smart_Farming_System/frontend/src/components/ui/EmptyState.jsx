import React from 'react';
import { FaInbox } from 'react-icons/fa';

export default function EmptyState({ 
  title = "No Data Available", 
  message = "There are no records to display at this moment.",
  icon: Icon = FaInbox,
  className = '' 
}) {
  return (
    <div className={`flex flex-col items-center justify-center text-center p-8 border border-dashed border-slate-200 dark:border-slate-700 rounded-3xl bg-slate-50/50 dark:bg-slate-800/20 ${className}`}>
      <div className="p-4 rounded-full bg-slate-100 dark:bg-slate-800 text-slate-400 mb-4 animate-bounce">
        <Icon className="text-3xl" />
      </div>
      <h4 className="text-base font-bold text-slate-700 dark:text-slate-200 mb-1">
        {title}
      </h4>
      <p className="text-xs text-slate-500 dark:text-slate-400 max-w-sm">
        {message}
      </p>
    </div>
  );
}
