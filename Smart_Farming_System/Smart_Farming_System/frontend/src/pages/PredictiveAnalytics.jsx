import React from 'react';
import { motion } from 'framer-motion';

export default function PredictiveAnalytics() {
  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="p-8 bg-white dark:bg-slate-800 rounded-3xl border border-slate-200 dark:border-slate-700 shadow-xl"
    >
      <h2 className="text-3xl font-extrabold text-slate-800 dark:text-white mb-2">
        Predictive Analytics
      </h2>
      <p className="text-slate-500 dark:text-slate-400 text-sm">
        Harvest crop yield and disease outbreak predictions.
      </p>
    </motion.div>
  );
}
