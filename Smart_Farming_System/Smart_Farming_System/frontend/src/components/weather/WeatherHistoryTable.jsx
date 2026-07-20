import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import Table from '../ui/Table';

const HEADERS = [
  "Fetched At",
  "Temp (°C)",
  "Humidity (%)",
  "Condition",
  "Rain Prob (%)",
  "Pressure (hPa)"
];

export default function WeatherHistoryTable({ history = [] }) {
  const formatTime = (timeStr) => {
    if (!timeStr) return '--:--';
    const date = new Date(timeStr);
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: false
    });
  };

  return (
    <Card hover className="flex flex-col">
      <SectionHeader 
        title="Weather Logging History" 
        subtitle={`Total logs loaded: ${history.length}`} 
      />

      <Table headers={HEADERS}>
        {history.map((row) => (
          <tr 
            key={row.id} 
            className="hover:bg-slate-50/50 dark:hover:bg-slate-750/10 text-xs text-slate-650 dark:text-slate-350 transition-colors"
          >
            <td className="px-6 py-4 font-semibold text-slate-700 dark:text-slate-200">
              {formatTime(row.fetched_at)}
            </td>
            <td className="px-6 py-4">{row.temp}</td>
            <td className="px-6 py-4">{row.humidity}</td>
            <td className="px-6 py-4 font-semibold">{row.condition_desc}</td>
            <td className="px-6 py-4">{Math.round(row.rain_probability * 100)}%</td>
            <td className="px-6 py-4">{row.pressure}</td>
          </tr>
        ))}
      </Table>
    </Card>
  );
}
