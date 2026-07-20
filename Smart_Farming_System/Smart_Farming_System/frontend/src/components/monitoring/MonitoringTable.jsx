import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import Table from '../ui/Table';

const HEADERS = [
  "Recorded At",
  "Temp (°C)",
  "Humidity (%)",
  "Soil Moist (%)",
  "Soil Temp (°C)",
  "Light (Lux)",
  "Water Level (%)"
];

export default function MonitoringTable({ history = [] }) {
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
        title="Historical Telemetry Stream" 
        subtitle={`Total logs loaded: ${history.length}`} 
      />

      <Table headers={HEADERS}>
        {history.map((row) => (
          <tr 
            key={row.id} 
            className="hover:bg-slate-50/50 dark:hover:bg-slate-750/10 text-xs text-slate-650 dark:text-slate-300 transition-colors"
          >
            <td className="px-6 py-4 font-semibold text-slate-700 dark:text-slate-200">
              {formatTime(row.recorded_at)}
            </td>
            <td className="px-6 py-4">{row.temperature}</td>
            <td className="px-6 py-4">{row.humidity}</td>
            <td className="px-6 py-4">{row.soil_moisture}</td>
            <td className="px-6 py-4">{row.soil_temperature}</td>
            <td className="px-6 py-4">{row.light_intensity}</td>
            <td className="px-6 py-4">{row.water_level}</td>
          </tr>
        ))}
      </Table>
    </Card>
  );
}
