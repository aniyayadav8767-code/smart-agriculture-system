import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import { FaInfoCircle, FaCheckCircle, FaChevronRight } from 'react-icons/fa';

export default function ActivityPanel({ activities = [] }) {
  const getIcon = (type) => {
    if (type.toUpperCase() === 'SUCCESS') {
      return <FaCheckCircle className="text-emerald-500 text-sm flex-shrink-0 mt-0.5" />;
    }
    return <FaInfoCircle className="text-slate-400 dark:text-slate-550 text-sm flex-shrink-0 mt-0.5" />;
  };

  return (
    <Card hover className="h-full flex flex-col">
      <SectionHeader 
        title="Recent Activity" 
        subtitle="Chronological audit trace" 
      />

      <div className="flex-1 space-y-4">
        {activities.map((activity) => (
          <div 
            key={activity.id} 
            className="flex items-start justify-between gap-3 pb-3 border-b border-slate-100 dark:border-slate-700/50 last:border-0 last:pb-0"
          >
            <div className="flex gap-2.5 min-w-0">
              {getIcon(activity.type)}
              <div className="min-w-0">
                <p className="text-xs font-semibold text-slate-700 dark:text-slate-200 leading-normal">
                  {activity.message}
                </p>
                <span className="text-[10px] text-slate-400 mt-0.5 block">
                  {activity.time}
                </span>
              </div>
            </div>
            <FaChevronRight className="text-slate-300 dark:text-slate-600 text-xs flex-shrink-0 self-center" />
          </div>
        ))}
      </div>
    </Card>
  );
}
