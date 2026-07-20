import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import Button from '../ui/Button';
import { FaPlay, FaFileDownload, FaCamera, FaCheck } from 'react-icons/fa';

export default function QuickActions() {
  return (
    <Card hover className="h-full">
      <SectionHeader 
        title="Quick Actions" 
        subtitle="Manual control triggers" 
      />

      <div className="grid grid-cols-2 gap-3">
        <Button 
          variant="primary" 
          className="flex flex-col items-center justify-center p-4 rounded-2xl h-[100px] gap-2 border border-emerald-400/10"
        >
          <FaPlay className="text-lg" />
          <span className="text-[11px] font-bold">Manual Pump</span>
        </Button>

        <Button 
          variant="secondary" 
          className="flex flex-col items-center justify-center p-4 rounded-2xl h-[100px] gap-2"
        >
          <FaFileDownload className="text-lg" />
          <span className="text-[11px] font-bold">Generate Report</span>
        </Button>

        <Button 
          variant="outline" 
          className="flex flex-col items-center justify-center p-4 rounded-2xl h-[100px] gap-2"
        >
          <FaCamera className="text-lg" />
          <span className="text-[11px] font-bold">Upload Image</span>
        </Button>

        <Button 
          variant="outline" 
          className="flex flex-col items-center justify-center p-4 rounded-2xl h-[100px] gap-2"
        >
          <FaCheck className="text-lg" />
          <span className="text-[11px] font-bold">Acknowledge All</span>
        </Button>
      </div>
    </Card>
  );
}
