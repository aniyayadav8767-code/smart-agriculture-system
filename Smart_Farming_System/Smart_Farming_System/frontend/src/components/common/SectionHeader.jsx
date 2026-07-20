import React from 'react';

export default function SectionHeader({ title, subtitle, className = '' }) {
  return (
    <div className={`mb-6 select-none ${className}`}>
      <h3 className="text-lg font-bold text-slate-800 dark:text-white">
        {title}
      </h3>
      {subtitle && (
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5">
          {subtitle}
        </p>
      )}
    </div>
  );
}
