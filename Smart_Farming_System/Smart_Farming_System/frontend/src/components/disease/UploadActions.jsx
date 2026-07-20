import React from 'react';
import Button from '../ui/Button';

export default function UploadActions({ onUpload, onCancel, disabled = false }) {
  return (
    <div className="flex items-center gap-3 w-full">
      <Button 
        onClick={onUpload} 
        disabled={disabled}
        variant="primary"
        className="flex-grow select-none"
      >
        Upload & Scan Leaf
      </Button>
      <Button 
        onClick={onCancel} 
        disabled={disabled}
        variant="outline"
        className="select-none"
      >
        Cancel
      </Button>
    </div>
  );
}
