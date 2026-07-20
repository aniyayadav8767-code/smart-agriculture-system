import React from 'react';

export default function Input({
  label,
  type = 'text',
  value,
  onChange,
  placeholder = '',
  disabled = false,
  error = '',
  required = false,
  className = ''
}) {
  return (
    <div className={`flex flex-col gap-1 w-full ${className}`}>
      {label && (
        <label className="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
          {label} {required && <span className="text-rose-500">*</span>}
        </label>
      )}
      <input
        type={type}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        disabled={disabled}
        className={`
          w-full px-4 py-3 rounded-xl bg-slate-50 dark:bg-slate-700/50 border border-slate-200 dark:border-slate-650
          text-slate-800 dark:text-white placeholder-slate-400 focus:outline-none focus:border-emerald-500 
          transition-colors disabled:opacity-50
          ${error ? 'border-rose-500 focus:border-rose-500' : ''}
        `}
      />
      {error && (
        <span className="text-xs text-rose-500 mt-0.5">
          {error}
        </span>
      )}
    </div>
  );
}
