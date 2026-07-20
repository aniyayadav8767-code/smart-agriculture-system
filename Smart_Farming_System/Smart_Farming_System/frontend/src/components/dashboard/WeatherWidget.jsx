import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import { FaCloudSun, FaTint, FaUmbrella, FaThermometerHalf } from 'react-icons/fa';

export default function WeatherWidget({ weather }) {
  return (
    <Card hover className="h-full">
      <SectionHeader 
        title="Weather Forecast" 
        subtitle="Local farm conditions" 
      />

      <div className="flex items-center gap-4 mb-6">
        <div className="p-4 rounded-3xl bg-amber-500/10 dark:bg-amber-500/5 text-amber-500">
          <FaCloudSun className="text-4xl animate-pulse" />
        </div>
        <div>
          <h4 className="text-3xl font-extrabold text-slate-800 dark:text-white">
            {weather.temp}°C
          </h4>
          <span className="text-xs font-semibold text-slate-500 dark:text-slate-400">
            {weather.condition_desc}
          </span>
        </div>
      </div>

      <div className="grid grid-cols-3 gap-2 border-t border-slate-100 dark:border-slate-700/50 pt-4">
        <div className="text-center">
          <FaTint className="text-blue-400 mx-auto mb-1 text-sm" />
          <span className="block text-[10px] text-slate-400 dark:text-slate-500 font-bold uppercase">Humidity</span>
          <span className="text-xs font-bold text-slate-700 dark:text-slate-200">{weather.humidity}%</span>
        </div>
        <div className="text-center">
          <FaUmbrella className="text-indigo-400 mx-auto mb-1 text-sm" />
          <span className="block text-[10px] text-slate-400 dark:text-slate-500 font-bold uppercase">Rain Prob</span>
          <span className="text-xs font-bold text-slate-700 dark:text-slate-200">{Math.round(weather.rain_probability * 100)}%</span>
        </div>
        <div className="text-center">
          <FaThermometerHalf className="text-rose-400 mx-auto mb-1 text-sm" />
          <span className="block text-[10px] text-slate-400 dark:text-slate-500 font-bold uppercase">Pressure</span>
          <span className="text-xs font-bold text-slate-700 dark:text-slate-200">{weather.pressure} hPa</span>
        </div>
      </div>
    </Card>
  );
}
