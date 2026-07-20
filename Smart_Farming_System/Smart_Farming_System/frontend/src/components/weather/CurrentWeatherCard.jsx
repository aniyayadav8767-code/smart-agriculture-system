import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import { FaCloudSun, FaTint, FaUmbrella, FaThermometerHalf, FaWind, FaCompressAlt } from 'react-icons/fa';

export default function CurrentWeatherCard({ weather }) {
  return (
    <Card hover className="h-full">
      <SectionHeader 
        title="Current Local Weather" 
        subtitle={`Last updated: ${weather.fetched_at ? new Date(weather.fetched_at).toLocaleTimeString() : 'Just now'}`} 
      />

      <div className="flex flex-col md:flex-row md:items-center justify-between gap-6 mb-8">
        <div className="flex items-center gap-4">
          <div className="p-5 rounded-3xl bg-amber-500/10 dark:bg-amber-500/5 text-amber-500">
            <FaCloudSun className="text-5xl animate-pulse" />
          </div>
          <div>
            <h4 className="text-4xl font-extrabold text-slate-800 dark:text-white">
              {weather.temp}°C
            </h4>
            <span className="text-sm font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
              {weather.condition_desc}
            </span>
          </div>
        </div>

        <div className="flex gap-4 text-xs font-semibold text-slate-450 dark:text-slate-400">
          <span>IP Forecast Feeder: <strong className="text-slate-650 dark:text-slate-200">OpenWeather Proxy</strong></span>
        </div>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 border-t border-slate-100 dark:border-slate-700/50 pt-6">
        <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50 dark:bg-slate-750/30">
          <FaTint className="text-blue-400 text-lg flex-shrink-0" />
          <div>
            <span className="block text-[10px] text-slate-400 dark:text-slate-550 font-bold uppercase">Humidity</span>
            <span className="text-sm font-extrabold text-slate-700 dark:text-slate-200">{weather.humidity}%</span>
          </div>
        </div>

        <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50 dark:bg-slate-750/30">
          <FaUmbrella className="text-indigo-400 text-lg flex-shrink-0" />
          <div>
            <span className="block text-[10px] text-slate-400 dark:text-slate-550 font-bold uppercase">Rain Prob</span>
            <span className="text-sm font-extrabold text-slate-700 dark:text-slate-200">{Math.round(weather.rain_probability * 100)}%</span>
          </div>
        </div>

        <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50 dark:bg-slate-750/30">
          <FaCompressAlt className="text-rose-400 text-lg flex-shrink-0" />
          <div>
            <span className="block text-[10px] text-slate-400 dark:text-slate-550 font-bold uppercase">Pressure</span>
            <span className="text-sm font-extrabold text-slate-700 dark:text-slate-200">{weather.pressure} hPa</span>
          </div>
        </div>

        <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50 dark:bg-slate-750/30">
          <FaWind className="text-teal-400 text-lg flex-shrink-0" />
          <div>
            <span className="block text-[10px] text-slate-400 dark:text-slate-550 font-bold uppercase">Wind Speed</span>
            <span className="text-sm font-extrabold text-slate-700 dark:text-slate-200">{weather.wind_speed || '12 km/h'}</span>
          </div>
        </div>
      </div>
    </Card>
  );
}
