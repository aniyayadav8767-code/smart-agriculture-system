// Centralized Disease Configuration for AgriSmart Disease Detection Module

export const cropConfig = {
  name: 'Capsicum annuum (Green Chilli)',
  placeholderMessage: 'AI analysis will be available after the AI model is integrated.',
  uploadLimits: {
    maxSizeLabel: '10 MB',
    maxSizeBytes: 10 * 1024 * 1024,
    supportedTypes: ['image/png', 'image/jpeg', 'image/jpg'],
    supportedLabels: 'PNG, JPG, JPEG'
  },
  severityColors: {
    low: 'optimal',
    medium: 'warning',
    high: 'danger'
  },
  statusColors: {
    Optimal: 'optimal',
    Resolved: 'optimal',
    Pending: 'info',
    Warning: 'warning',
    Danger: 'danger'
  }
};

export const mockDiseaseStats = {
  totalUploads: 48,
  healthyLeaves: 41,
  diseasedLeaves: 7,
  pendingAI: 0,
  pieData: [
    { name: 'Healthy', value: 41, fill: '#10b981' },
    { name: 'Diseased', value: 7, fill: '#f43f5e' }
  ]
};

export default cropConfig;
