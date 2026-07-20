import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import Button from '../ui/Button';
import { FaExclamationTriangle, FaTimesCircle, FaInfoCircle } from 'react-icons/fa';

export default function AlertsPanel({ alerts = [] }) {
  const getIcon = (type) => {
    switch (type.toUpperCase()) {
      case 'DANGER':
      case 'ALERT':
        return <FaTimesCircle className="text-rose-500 text-lg flex-shrink-0 mt-0.5" />;
      case 'WARNING':
        return <FaExclamationTriangle className="text-amber-500 text-lg flex-shrink-0 mt-0.5" />;
      default:
        return <FaInfoCircle className="text-blue-500 text-lg flex-shrink-0 mt-0.5" />;
    }
  };

  return (
    <Card hover className="h-full flex flex-col">
      <SectionHeader 
        title="Active Alerts" 
        subtitle="Critical system warnings" 
      />

      <div className="flex-1 space-y-4">
        {alerts.map((alert) => (
          <div 
            key={alert.id} 
            className="flex gap-3 p-3.5 rounded-2xl border border-slate-100 dark:border-slate-700/50 bg-slate-50/50 dark:bg-slate-750/10"
          >
            {getIcon(alert.type)}
            <div className="flex-1 min-w-0">
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-bold text-slate-700 dark:text-slate-200 truncate">
                  {alert.title}
                </span>
                <span className="text-[10px] text-slate-400 flex-shrink-0">
                  {alert.time}
                </span>
              </div>
              <p className="text-[11px] text-slate-500 dark:text-slate-400 mt-1 leading-normal">
                {alert.message}
              </p>
              <div className="mt-2.5 flex justify-end">
                <Button variant="outline" className="text-[10px] px-2.5 py-1 rounded-lg">
                  Acknowledge
                </Button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </Card>
  );
}
