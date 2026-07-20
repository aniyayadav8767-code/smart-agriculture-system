import React, { useState, useEffect } from 'react';
import { diseaseService } from '../services/diseaseService';

import WelcomeHeader from '../components/dashboard/WelcomeHeader';
import ImageUploader from '../components/disease/ImageUploader';
import ImagePreview from '../components/disease/ImagePreview';
import UploadActions from '../components/disease/UploadActions';
import PredictionCard from '../components/disease/PredictionCard';
import DiseaseStatistics from '../components/disease/DiseaseStatistics';
import DiseaseHistoryTable from '../components/disease/DiseaseHistoryTable';
import UploadStatusBadge from '../components/disease/UploadStatusBadge';
import Loader from '../components/ui/Loader';
import EmptyState from '../components/ui/EmptyState';
import Button from '../components/ui/Button';
import Card from '../components/ui/Card';
import SectionHeader from '../components/common/SectionHeader';
import Modal from '../components/ui/Modal';

export default function DiseaseDetection() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);
  const [diseaseHistory, setDiseaseHistory] = useState([]);
  
  // File upload states
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [uploadedImage, setUploadedImage] = useState(null);
  const [uploadState, setUploadState] = useState('no_image'); // no_image, selected, uploading, success

  // Inspect Modal states
  const [inspectModalOpen, setInspectModalOpen] = useState(false);
  const [selectedInspectRow, setSelectedInspectRow] = useState(null);

  const fetchDiseaseHistory = async (isManual = false) => {
    if (isManual) {
      setRefreshing(true);
    } else {
      setError(null);
    }

    try {
      const historyRes = await diseaseService.getHistory(20);
      const history = historyRes?.data || historyRes;
      setDiseaseHistory(history || []);
      setError(null);
    } catch (err) {
      console.error("Failed querying disease logs:", err);
      if (diseaseHistory.length === 0) {
        setError("Unable to sync diagnostic logs. Check server connectivity.");
      }
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  // 1. Load history when page opens (NO 30s background polling)
  useEffect(() => {
    fetchDiseaseHistory();
  }, []);

  const handleFileSelect = (file) => {
    setSelectedFile(file);
    setUploadProgress(0);
    setUploadedImage(null);
    setUploadState('selected');
  };

  const handleUpload = async () => {
    if (!selectedFile) return;

    setUploading(true);
    setUploadState('uploading');
    setUploadProgress(10);

    // Simulated progress ticks for upload visual tracking
    const progressInterval = setInterval(() => {
      setUploadProgress(prev => {
        if (prev >= 85) {
          clearInterval(progressInterval);
          return 85;
        }
        return prev + 15;
      });
    }, 120);

    try {
      const uploadRes = await diseaseService.uploadImage(selectedFile);
      clearInterval(progressInterval);
      setUploadProgress(100);
      setUploadState('success');
      
      const imgData = uploadRes?.data || uploadRes;
      setUploadedImage(imgData);

      // 2. Refresh the history automatically after a successful upload
      setTimeout(() => {
        fetchDiseaseHistory(false);
        setSelectedFile(null);
        setUploading(false);
        setUploadState('no_image');
      }, 1200);

    } catch (err) {
      clearInterval(progressInterval);
      setUploading(false);
      setUploadState('selected');
      alert(err.response?.data?.message || "File upload pipeline failed. Support types: JPG/JPEG/PNG.");
    }
  };

  const handleCancel = () => {
    setSelectedFile(null);
    setUploadProgress(0);
    setUploadedImage(null);
    setUploadState('no_image');
  };

  const handleInspectRow = (row) => {
    setSelectedInspectRow(row);
    setInspectModalOpen(true);
  };

  // Initial loading indicators
  if (loading && diseaseHistory.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <Loader size="lg" />
        <span className="text-sm font-semibold text-slate-500 font-sans">Retrieving diagnostic history...</span>
      </div>
    );
  }

  return (
    <div className="space-y-8 select-none font-sans">
      {/* Welcome header containing manual refresh button */}
      <WelcomeHeader 
        username="Operator" 
        onRefresh={() => fetchDiseaseHistory(true)}
        refreshing={refreshing}
      />

      {/* Upload and AI Predictors Panel */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-6">
          <Card hover className="p-6">
            <div className="flex items-center justify-between mb-6">
              <SectionHeader 
                title="Crop Leaf Scanner" 
                subtitle="Upload leaf photo to register in cultivation logs" 
                className="mb-0"
              />
              <UploadStatusBadge state={uploadState} />
            </div>

            {!selectedFile ? (
              <ImageUploader onFileSelect={handleFileSelect} />
            ) : (
              <div className="space-y-6">
                <ImagePreview file={selectedFile} progress={uploadProgress} />
                <UploadActions 
                  onUpload={handleUpload} 
                  onCancel={handleCancel}
                  disabled={uploading}
                />
              </div>
            )}
          </Card>
        </div>

        {/* Statistics and Offline prediction slots */}
        <div className="flex flex-col gap-6">
          <DiseaseStatistics />
          <PredictionCard uploadedImage={uploadedImage} />
        </div>
      </div>

      {/* History log tables list */}
      <DiseaseHistoryTable 
        history={diseaseHistory} 
        onActionClick={handleInspectRow}
      />

      {/* Detailed Diagnostics Inspection Modal */}
      {selectedInspectRow && (
        <Modal
          isOpen={inspectModalOpen}
          onClose={() => setInspectModalOpen(false)}
          title="Leaf Diagnostic Report"
        >
          <div className="space-y-6 text-xs text-slate-650 dark:text-slate-300 font-sans font-semibold">
            {selectedInspectRow.image_path && (
              <div className="aspect-video w-full rounded-2xl overflow-hidden bg-slate-100 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                <img 
                  src={`http://localhost:5000${selectedInspectRow.image_path}`} 
                  alt="Inspected Leaf" 
                  className="w-full h-full object-contain"
                  onError={(e) => {
                    e.target.src = 'https://images.unsplash.com/photo-1592417817098-8f3d6eb19675?q=80&w=300&auto=format&fit=crop';
                  }}
                />
              </div>
            )}

            <div className="grid grid-cols-2 gap-4 border-b border-slate-100 dark:border-slate-700/50 pb-4">
              <div>
                <span className="block text-[10px] text-slate-400 uppercase">Disease Type</span>
                <span className="text-sm font-bold text-slate-800 dark:text-white">
                  {selectedInspectRow.disease_name || 'AI Prediction Pending'}
                </span>
              </div>
              <div>
                <span className="block text-[10px] text-slate-400 uppercase">Confidence</span>
                <span className="text-sm font-bold text-emerald-500">
                  {selectedInspectRow.confidence ? `${selectedInspectRow.confidence}%` : '--'}
                </span>
              </div>
            </div>

            <div className="space-y-2">
              <span className="block text-[10px] text-slate-400 uppercase">Recommendation</span>
              <p className="leading-relaxed font-normal text-slate-500 dark:text-slate-400">
                {selectedInspectRow.recommendation || 'AI model is not yet connected to the pipeline. Leaf recommendations will populate here after integration.'}
              </p>
            </div>
          </div>
        </Modal>
      )}
    </div>
  );
}
