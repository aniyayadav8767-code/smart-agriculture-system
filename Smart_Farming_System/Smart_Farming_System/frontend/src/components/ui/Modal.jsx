import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FaTimes } from 'react-icons/fa';
import Button from './Button';

export default function Modal({ 
  isOpen, 
  onClose, 
  title, 
  children,
  size = 'md'
}) {
  const sizeClasses = {
    sm: 'max-w-md',
    md: 'max-w-lg',
    lg: 'max-w-2xl',
    xl: 'max-w-4xl'
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          {/* Overlay */}
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/60 backdrop-blur-sm"
          />

          {/* Modal Container */}
          <motion.div 
            initial={{ opacity: 0, scale: 0.95, y: 15 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 15 }}
            className={`
              relative w-full ${sizeClasses[size]} bg-white dark:bg-slate-800 
              border border-slate-200 dark:border-slate-700 rounded-3xl shadow-2xl 
              overflow-hidden z-50 max-h-[90vh] flex flex-col
            `}
          >
            {/* Header */}
            <div className="flex items-center justify-between px-6 py-4 border-b border-slate-250 dark:border-slate-700">
              <h3 className="text-lg font-bold text-slate-800 dark:text-white">
                {title}
              </h3>
              <button 
                onClick={onClose}
                className="p-1 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 text-slate-500"
              >
                <FaTimes />
              </button>
            </div>

            {/* Body */}
            <div className="flex-1 p-6 overflow-y-auto">
              {children}
            </div>

            {/* Footer */}
            <div className="px-6 py-4 border-t border-slate-250 dark:border-slate-700 flex justify-end gap-3 bg-slate-50 dark:bg-slate-750/30">
              <Button variant="outline" onClick={onClose}>
                Close
              </Button>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
