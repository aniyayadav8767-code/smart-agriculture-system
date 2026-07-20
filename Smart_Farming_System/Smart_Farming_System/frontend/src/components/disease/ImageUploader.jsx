import React, { useRef, useState } from 'react';
import { FaCloudUploadAlt } from 'react-icons/fa';
import cropConfig from '../../data/diseaseConfig';

export default function ImageUploader({ onFileSelect }) {
  const fileInputRef = useRef(null);
  const [dragActive, setDragActive] = useState(false);
  const limits = cropConfig.uploadLimits;

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      validateAndSelect(e.dataTransfer.files[0]);
    }
  };

  const handleBrowse = () => {
    fileInputRef.current.click();
  };

  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      validateAndSelect(e.target.files[0]);
    }
  };

  const validateAndSelect = (file) => {
    // Check file type
    if (!limits.supportedTypes.includes(file.type)) {
      alert(`Invalid format. Supported types: ${limits.supportedLabels}`);
      return;
    }
    // Check size
    if (file.size > limits.maxSizeBytes) {
      alert(`File size exceeds limit of ${limits.maxSizeLabel}.`);
      return;
    }
    onFileSelect(file);
  };

  return (
    <div 
      onDragEnter={handleDrag}
      onDragOver={handleDrag}
      onDragLeave={handleDrag}
      onDrop={handleDrop}
      className={`
        flex flex-col items-center justify-center p-8 border-2 border-dashed rounded-3xl text-center cursor-pointer transition-all select-none
        ${dragActive 
          ? 'border-emerald-500 bg-emerald-50/20 dark:bg-emerald-950/10' 
          : 'border-slate-350 dark:border-slate-700 bg-slate-50/50 dark:bg-slate-800/10 hover:border-slate-300 dark:hover:border-slate-600'}
      `}
      onClick={handleBrowse}
    >
      <input 
        type="file"
        ref={fileInputRef}
        onChange={handleChange}
        accept="image/*"
        className="hidden"
      />
      <div className="p-4 rounded-full bg-emerald-500/10 dark:bg-emerald-500/5 text-emerald-500 mb-4 animate-bounce">
        <FaCloudUploadAlt className="text-4xl" />
      </div>
      <h4 className="text-base font-bold text-slate-850 dark:text-slate-200 mb-1">
        Drag & Drop Leaf Photo
      </h4>
      <p className="text-xs text-slate-450 dark:text-slate-400 max-w-xs leading-normal">
        or <span className="text-emerald-500 font-bold hover:underline">browse files</span> from your local device.
      </p>
      <div className="flex gap-4 text-[10px] font-bold text-slate-400 dark:text-slate-550 mt-4 uppercase tracking-wider">
        <span>Formats: {limits.supportedLabels}</span>
        <span>Max Size: {limits.maxSizeLabel}</span>
      </div>
    </div>
  );
}
