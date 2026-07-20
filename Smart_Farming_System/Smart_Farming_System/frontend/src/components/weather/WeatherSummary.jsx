import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import StatusBadge from '../common/StatusBadge';
import { cropWeatherAlertThresholds } from '../../data/weatherConfig';

export default function WeatherSummary({ weather }) {
  const t = cropWeatherAlertThresholds;
  
  const isTempHigh = weather.temp > t.temp_max;
  const isTempLow = weather.temp < t.temp_min;
  const isHumHigh = weather.humidity > t.humidity_max;
  const isRainHigh = weather.rain_probability > t.rain_prob_alert;

  return (
    <Card hover className="h-full flex flex-col justify-between">
      <SectionHeader 
        title="Crop Climate Impact" 
        subtitle="Vulnerability review for Chilli crops" 
      />

      <div className="space-y-4">
        {/* Temp Review */}
        <div className="flex items-center justify-between gap-4 pb-3 border-b border-slate-100 dark:border-slate-700/50">
          <span className="text-xs font-semibold text-slate-600 dark:text-slate-350">Thermal Level</span>
          {isTempHigh ? (
            <StatusBadge status="Heat Stress Risk" type="danger" />
          ) : isTempLow ? (
            <StatusBadge status="Cold Stress Risk" type="warning" />
          ) : (
            <StatusBadge status="Optimal" type="optimal" />
          )}
        </div>

        {/* Humidity Review */}
        <div className="flex items-center justify-between gap-4 pb-3 border-b border-slate-100 dark:border-slate-700/50">
          <span className="text-xs font-semibold text-slate-600 dark:text-slate-350">Humidity Level</span>
          {isHumHigh ? (
            <StatusBadge status="Outbreak Risk" type="danger" />
          ) : (
            <StatusBadge status="Optimal" type="optimal" />
          )}
        </div>

        {/* Rain Review */}
        <div className="flex items-center justify-between gap-4 pb-3 border-b border-slate-100 dark:border-slate-700/50">
          <span className="text-xs font-semibold text-slate-600 dark:text-slate-350">Rain Risk</span>
          {isRainHigh ? (
            <StatusBadge status="Waterlog Warning" type="danger" />
          ) : (
            <StatusBadge status="Safe" type="optimal" />
          )}
        </div>
      </div>

      <p className="text-[11px] text-slate-450 dark:text-slate-500 mt-4 leading-normal">
        Chilli crops thrive best in ambient ranges between {t.temp_min}°C and {t.temp_max}°C. Out-of-bound variables will trigger automatic alerts.
      </p>
    </Card>
  );
}
