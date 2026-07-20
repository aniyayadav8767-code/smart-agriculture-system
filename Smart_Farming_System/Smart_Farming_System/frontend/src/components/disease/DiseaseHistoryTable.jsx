import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import Table from '../ui/Table';
import StatusBadge from '../common/StatusBadge';
import Button from '../ui/Button';
import { cropConfig } from '../../data/diseaseConfig';

const HEADERS = [
  "Upload Thumbnail",
  "Placeholder Prediction",
  "Classification Status",
  "Upload Date & Time",
  "Action"
];

export default function DiseaseHistoryTable({ 
  history = [], 
  baseUrl = 'http://localhost:5000',
  onActionClick 
}) {
  const formatTime = (timeStr) => {
    if (!timeStr) return '--:--';
    const date = new Date(timeStr);
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      hour12: false
    });
  };

  const getFullImageUrl = (path) => {
    if (!path) return '';
    if (path.startsWith('http')) return path;
    return `${baseUrl}${path}`;
  };

  return (
    <Card hover className="flex flex-col">
      <SectionHeader 
        title="Diagnostic History & Scans Log" 
        subtitle={`Total uploads matched: ${history.length}`} 
      />

      <Table headers={HEADERS}>
        {history.map((row) => (
          <tr 
            key={row.id} 
            className="hover:bg-slate-50/50 dark:hover:bg-slate-750/10 text-xs text-slate-650 dark:text-slate-350 transition-colors"
          >
            {/* Thumbnail */}
            <td className="px-6 py-4">
              {row.image_path ? (
                <img 
                  src={getFullImageUrl(row.image_path)} 
                  alt="Leaf Thumbnail" 
                  className="w-10 h-10 rounded-lg object-cover border border-slate-200 dark:border-slate-700 shadow-sm"
                  onError={(e) => {
                    e.target.src = 'https://images.unsplash.com/photo-1592417817098-8f3d6eb19675?q=80&w=60&auto=format&fit=crop';
                  }}
                />
              ) : (
                <div className="w-10 h-10 rounded-lg bg-slate-100 dark:bg-slate-800 flex items-center justify-center text-[10px] text-slate-450">
                  N/A
                </div>
              )}
            </td>
            
            {/* Placeholder Prediction */}
            <td className="px-6 py-4 italic text-slate-450 dark:text-slate-500">
              {row.disease_name || 'AI Classifier Offline'}
            </td>
            
            {/* Classification Status */}
            <td className="px-6 py-4">
              <StatusBadge 
                status={row.status || 'Pending AI'} 
                type={cropConfig.statusColors[row.status] || 'warning'} 
              />
            </td>
            
            {/* Upload Date & Time */}
            <td className="px-6 py-4 text-slate-400">
              {formatTime(row.detected_at || row.uploaded_at)}
            </td>

            {/* Action Button */}
            <td className="px-6 py-4">
              <Button 
                variant="outline" 
                className="text-[10px] px-2.5 py-1.5 rounded-lg active:scale-95"
                onClick={() => onActionClick && onActionClick(row)}
              >
                Inspect
              </Button>
            </td>
          </tr>
        ))}
      </Table>
    </Card>
  );
}
