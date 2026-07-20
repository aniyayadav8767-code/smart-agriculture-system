import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import { FaCloudSun, FaCloudRain, FaSun, FaCloud } from 'react-icons/fa';

export default function ForecastCard({ forecast = [] }) {
  const getIcon = (cond) => {
    switch (cond.toLowerCase()) {
      case 'heavy rain':
      case 'rain':
      case 'showers':
        return <FaCloudRain className="text-indigo-400 text-2xl mx-auto my-2" />;
      case 'partly cloudy':
      case 'cloudy':
        return <FaCloud className="text-slate-400 text-2xl mx-auto my-2" />;
      default:
        return <FaSun className="text-amber-500 text-2xl mx-auto my-2" />;
    }
  };

  return (
    <Card hover className="w-full">
      <SectionHeader 
        title="7-Day Agricultural Forecast" 
        subtitle="Calculated weekly crop climate projections" 
      />

      <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-4">
        {forecast.map((f, idx) => (
          <div 
            key={idx} 
            className="p-4 rounded-2xl border border-slate-100 dark:border-slate-700/50 bg-slate-50/50 dark:bg-slate-750/10 text-center flex flex-col justify-between"
          >
            <span className="text-xs font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider">{f.day}</span>
            {getIcon(f.condition)}
            <div>
              <span className="block text-base font-extrabold text-slate-800 dark:text-white">{f.temp}°C</span>
              <span className="block text-[10px] font-bold text-emerald-500 mt-0.5">Rain: {Math.round(f.rainProbability * 100)}%</span>
            </div>
          </div>
        ))}
      </div>
    </Card>
  );
}
