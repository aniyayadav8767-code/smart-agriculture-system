import React from 'react';
import Card from '../ui/Card';

export default function ImagePreview({ file, progress = 0 }) {
  if (!file) return null;

  // Format bytes to clean units
  const formatBytes = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  const previewUrl = URL.createObjectURL(file);
  const selectTime = new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });

  return (
    <div className="space-y-4">
      <div className="relative aspect-video rounded-2xl overflow-hidden border border-slate-200 dark:border-slate-700 bg-slate-100 dark:bg-slate-800">
        <img 
          src={previewUrl} 
          alt="Chilli Leaf Preview" 
          className="w-full h-full object-contain"
        />
      </div>

      <div className="grid grid-cols-2 gap-4 text-xs font-semibold text-slate-500 dark:text-slate-450 border border-slate-100 dark:border-slate-750/30 p-3 rounded-2xl bg-slate-50/50 dark:bg-slate-800/10">
        <div className="truncate">
          <span className="block text-[10px] text-slate-400 font-bold uppercase">Filename</span>
          <span className="text-slate-700 dark:text-slate-300">{file.name}</span>
        </div>
        <div>
          <span className="block text-[10px] text-slate-400 font-bold uppercase">File Size</span>
          <span className="text-slate-700 dark:text-slate-300">{formatBytes(file.size)}</span>
        </div>
        <div>
          <span className="block text-[10px] text-slate-400 font-bold uppercase">Selection Time</span>
          <span className="text-slate-700 dark:text-slate-300">{selectTime}</span>
        </div>
        <div>
          <span className="block text-[10px] text-slate-400 font-bold uppercase">Status</span>
          <span className="text-emerald-500 font-bold">Image Selected</span>
        </div>
      </div>

      {progress > 0 && (
        <div className="space-y-1">
          <div className="flex items-center justify-between text-[11px] font-semibold text-slate-500">
            <span>Uploading Leaf Scan...</span>
            <span>{progress}%</span>
          </div>
          <div className="w-full h-2 rounded-full bg-slate-100 dark:bg-slate-700 overflow-hidden">
            <div 
              className="h-full bg-emerald-500 transition-all duration-350 rounded-full"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>
      )}
    </div>
  );
}
