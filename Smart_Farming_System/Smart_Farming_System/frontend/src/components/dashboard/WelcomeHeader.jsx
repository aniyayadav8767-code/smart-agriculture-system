import React from 'react';
import Clock from '../common/Clock';
import { FaSync } from 'react-icons/fa';

export default function WelcomeHeader({ 
  username = 'Operator', 
  onRefresh, 
  refreshing = false 
}) {
  return (
    <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 bg-gradient-to-r from-emerald-500/10 to-emerald-600/5 dark:from-emerald-500/5 dark:to-transparent border border-emerald-500/10 dark:border-slate-800 rounded-3xl mb-8 select-none">
      <div>
        <h2 className="text-2xl font-bold text-slate-800 dark:text-white">
          Welcome back, {username}!
        </h2>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          System is monitoring Chilli cultivation node: <span className="font-semibold text-emerald-500 dark:text-emerald-400">esp8266_chilli_01</span>
        </p>
      </div>
      <div className="flex items-center gap-4">
        <Clock />
        {onRefresh && (
          <button
            onClick={onRefresh}
            disabled={refreshing}
            className="p-2.5 rounded-xl bg-white dark:bg-slate-700 border border-slate-200 dark:border-slate-600 hover:bg-slate-100 dark:hover:bg-slate-650 transition-colors disabled:opacity-50 active:scale-95"
            title="Manual Refresh"
          >
            <FaSync className={`text-xs text-slate-500 dark:text-slate-300 ${refreshing ? 'animate-spin' : ''}`} />
          </button>
        )}
      </div>
    </div>
  );
}
