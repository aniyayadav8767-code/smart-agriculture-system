import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import StatusBadge from '../common/StatusBadge';

export default function CropHealthWidget({ diagnosis }) {
  return (
    <Card hover className="h-full">
      <SectionHeader 
        title="Crop Health Scanner" 
        subtitle="Latest diagnosis summary" 
      />

      <div className="flex items-start gap-4 mb-4">
        {diagnosis.image_url && (
          <img 
            src={diagnosis.image_url} 
            alt="Leaf Scanner Preview" 
            className="w-16 h-16 rounded-2xl object-cover border border-slate-200 dark:border-slate-700 shadow-sm"
          />
        )}
        <div className="flex-1">
          <div className="flex items-center justify-between gap-2">
            <h4 className="text-base font-bold text-slate-800 dark:text-white leading-tight">
              {diagnosis.disease_name}
            </h4>
            <StatusBadge status={diagnosis.status} type={diagnosis.status === 'Optimal' ? 'optimal' : 'warning'} />
          </div>
          <span className="block text-xs font-semibold text-emerald-500 mt-1">
            Confidence: {diagnosis.confidence}%
          </span>
          <span className="text-[10px] text-slate-400 mt-0.5 block">
            Detected: {diagnosis.detected_at}
          </span>
        </div>
      </div>

      <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-750/30 border border-slate-100 dark:border-slate-700/50">
        <span className="block text-[10px] font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider mb-1">Recommendation</span>
        <p className="text-xs text-slate-600 dark:text-slate-350 leading-relaxed">
          {diagnosis.recommendation}
        </p>
      </div>
    </Card>
  );
}
