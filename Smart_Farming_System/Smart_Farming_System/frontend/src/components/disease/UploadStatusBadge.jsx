import React from 'react';
import StatusBadge from '../common/StatusBadge';

export default function UploadStatusBadge({ state = 'no_image' }) {
  const states = {
    no_image: { label: 'No Image', type: 'secondary' },
    selected: { label: 'Image Selected', type: 'info' },
    uploading: { label: 'Uploading...', type: 'warning' },
    success: { label: 'Upload Successful', type: 'optimal' },
    waiting_ai: { label: 'Waiting for AI Analysis', type: 'warning' }
  };

  const current = states[state.toLowerCase()] || states.no_image;

  return (
    <StatusBadge status={current.label} type={current.type} />
  );
}
