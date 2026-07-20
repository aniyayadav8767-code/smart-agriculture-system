import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import StatusBadge from '../common/StatusBadge';
import { cropConfig } from '../../data/diseaseConfig';
import { FaBrain, FaLock } from 'react-icons/fa';

export default function PredictionCard({ uploadedImage }) {
  const placeholders = {
    disease_name: 'Pending Integration',
    confidence: '--',
    severity: 'Pending',
    recommendation: 'AI model is not yet connected to the pipeline. Leaf diagnostic suggestions will populate here.'
  };

  return (
    <Card hover className="h-full flex flex-col justify-between">
      <SectionHeader 
        title="AI Disease Classification" 
        subtitle={`Crop: ${cropConfig.name}`} 
      />

      <div className="flex-1 flex flex-col items-center justify-center text-center py-4 select-none">
        <div className="relative p-4 rounded-full bg-slate-100 dark:bg-slate-700 text-slate-400 dark:text-slate-500 mb-4">
          <FaBrain className="text-4xl animate-pulse" />
          <div className="absolute -bottom-1 -right-1 p-1.5 rounded-full bg-amber-500 text-white text-xs border border-white dark:border-slate-800">
            <FaLock />
          </div>
        </div>

        <h4 className="text-sm font-bold text-slate-700 dark:text-slate-200 mb-2">
          AI Classifier Model Offline
        </h4>
        
        <p className="text-xs text-slate-500 dark:text-slate-400 max-w-xs leading-relaxed font-semibold">
          {cropConfig.placeholderMessage}
        </p>
      </div>

      {/* Placeholder parameters panel */}
      <div className="space-y-3 border-t border-b border-slate-100 dark:border-slate-700/50 py-4 my-4 text-xs font-semibold text-slate-600 dark:text-slate-350">
        <div className="flex items-center justify-between gap-4">
          <span>Disease Name</span>
          <span className="text-slate-450 dark:text-slate-550 font-bold">{placeholders.disease_name}</span>
        </div>
        <div className="flex items-center justify-between gap-4">
          <span>Confidence</span>
          <span className="text-slate-450 dark:text-slate-550 font-bold">{placeholders.confidence}</span>
        </div>
        <div className="flex items-center justify-between gap-4">
          <span>Severity</span>
          <span className="text-slate-450 dark:text-slate-550 font-bold">{placeholders.severity}</span>
        </div>
        <div className="flex flex-col gap-1">
          <span>Recommendation</span>
          <p className="text-[11px] text-slate-450 leading-relaxed font-normal">{placeholders.recommendation}</p>
        </div>
      </div>

      {uploadedImage && (
        <div className="p-3.5 rounded-xl bg-emerald-500/10 border border-emerald-500/10 text-[10px] text-emerald-600 dark:text-emerald-400 font-semibold break-all text-left mb-4">
          <span className="block font-bold text-slate-450 uppercase tracking-wider mb-1">Image Registered in DB</span>
          Path: {uploadedImage.image_path}
        </div>
      )}

      <div className="flex justify-between items-center text-[10px] text-slate-400">
        <span>Classifier State: <strong className="text-amber-500">DEFERRED</strong></span>
        <StatusBadge status="Integration" type="warning" />
      </div>
    </Card>
  );
}
