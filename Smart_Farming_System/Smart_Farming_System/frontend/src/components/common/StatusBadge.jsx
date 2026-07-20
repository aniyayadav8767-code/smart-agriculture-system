import React from 'react';

export default function StatusBadge({ status, type = 'optimal' }) {
  const styles = {
    optimal: 'bg-emerald-50 text-emerald-800 dark:bg-emerald-950/30 dark:text-emerald-400 border border-emerald-250 dark:border-emerald-800/40',
    warning: 'bg-amber-50 text-amber-800 dark:bg-amber-950/30 dark:text-amber-400 border border-amber-250 dark:border-amber-800/40',
    danger: 'bg-rose-50 text-rose-800 dark:bg-rose-950/30 dark:text-rose-400 border border-rose-250 dark:border-rose-800/40',
    info: 'bg-blue-50 text-blue-800 dark:bg-blue-950/30 dark:text-blue-400 border border-blue-250 dark:border-blue-800/40'
  };

  const currentStyle = styles[type.toLowerCase()] || styles.info;

  return (
    <span className={`px-2.5 py-1 rounded-full text-xs font-semibold select-none ${currentStyle}`}>
      {status}
    </span>
  );
}
