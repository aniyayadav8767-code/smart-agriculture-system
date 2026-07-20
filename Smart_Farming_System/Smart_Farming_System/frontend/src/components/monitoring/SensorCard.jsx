import React from 'react';
import Card from '../ui/Card';
import StatusBadge from '../common/StatusBadge';

export default function SensorCard({ 
  title, 
  value, 
  unit, 
  status, 
  icon: Icon,
  badgeType = 'optimal'
}) {
  return (
    <Card hover className="flex flex-col justify-between p-5 min-h-[130px]">
      <div className="flex items-start justify-between w-full">
        <div>
          <span className="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider select-none">
            {title}
          </span>
          <h4 className="text-2xl font-bold text-slate-800 dark:text-white mt-1">
            {value !== undefined && value !== null ? `${value} ` : '-- '}
            <span className="text-sm font-medium text-slate-400">{unit}</span>
          </h4>
        </div>
        <div className="p-3 rounded-2xl bg-slate-50 dark:bg-slate-700/50 text-slate-500 dark:text-slate-350">
          <Icon className="text-xl" />
        </div>
      </div>

      <div className="flex items-center justify-between mt-3">
        <span className="text-[10px] text-slate-400 dark:text-slate-500 select-none">
          Live Telemetry
        </span>
        <StatusBadge status={status} type={badgeType} />
      </div>
    </Card>
  );
}
