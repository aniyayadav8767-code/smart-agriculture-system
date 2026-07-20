import React from 'react';

export default function Footer() {
  return (
    <footer className="py-6 text-center text-xs text-slate-400 border-t border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800">
      <div className="container mx-auto px-6">
        Smart Agriculture Monitoring and Automation Console &copy; {new Date().getFullYear()}
      </div>
    </footer>
  );
}
