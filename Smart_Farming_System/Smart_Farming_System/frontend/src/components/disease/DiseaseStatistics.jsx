import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import { mockDiseaseStats } from '../../data/diseaseConfig';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts';
import { FaInbox, FaShieldAlt, FaNotesMedical, FaClock } from 'react-icons/fa';

export default function DiseaseStatistics() {
  const stats = mockDiseaseStats;

  return (
    <Card hover className="h-full flex flex-col justify-between">
      <div>
        <SectionHeader 
          title="Field Scan Distribution" 
          subtitle="Leaf classifications comparison" 
        />

        {/* Recharts PieChart */}
        <div className="w-full h-[150px] mb-4 flex items-center justify-center">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={stats.pieData}
                cx="50%"
                cy="50%"
                innerRadius={40}
                outerRadius={60}
                paddingAngle={5}
                dataKey="value"
              >
                {stats.pieData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: '#1e293b', 
                  border: 'none', 
                  borderRadius: '12px',
                  color: '#fff',
                  fontSize: '11px'
                }}
              />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Legend stats */}
        <div className="grid grid-cols-2 gap-3 text-xs font-semibold text-slate-600 dark:text-slate-350">
          <div className="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 dark:bg-slate-750/30">
            <FaInbox className="text-emerald-500 text-sm flex-shrink-0" />
            <div>
              <span className="block text-[9px] text-slate-400 font-bold uppercase">Total Uploads</span>
              <span className="font-extrabold">{stats.totalUploads}</span>
            </div>
          </div>

          <div className="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 dark:bg-slate-750/30">
            <FaShieldAlt className="text-emerald-505 text-sm flex-shrink-0" />
            <div>
              <span className="block text-[9px] text-slate-400 font-bold uppercase">Healthy</span>
              <span className="font-extrabold">{stats.healthyLeaves}</span>
            </div>
          </div>

          <div className="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 dark:bg-slate-750/30">
            <FaNotesMedical className="text-rose-500 text-sm flex-shrink-0" />
            <div>
              <span className="block text-[9px] text-slate-400 font-bold uppercase">Diseased</span>
              <span className="font-extrabold">{stats.diseasedLeaves}</span>
            </div>
          </div>

          <div className="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 dark:bg-slate-750/30">
            <FaClock className="text-amber-500 text-sm flex-shrink-0" />
            <div>
              <span className="block text-[9px] text-slate-400 font-bold uppercase">Pending AI</span>
              <span className="font-extrabold">{stats.pendingAI}</span>
            </div>
          </div>
        </div>
      </div>
      
      <p className="text-[10px] text-slate-450 dark:text-slate-500 mt-4 leading-normal font-medium border-t border-slate-100 dark:border-slate-700/50 pt-3">
        Consolidated scan distributions for chilli cultivars. Pending AI analysis tracks scans awaiting model predictions.
      </p>
    </Card>
  );
}
