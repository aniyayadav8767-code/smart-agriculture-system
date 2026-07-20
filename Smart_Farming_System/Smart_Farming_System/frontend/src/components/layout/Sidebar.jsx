import React from 'react';
import { NavLink } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  FaChartPie, FaTv, FaLeaf, FaCloudSun, 
  FaBrain, FaWater, FaBell, FaFileAlt, 
  FaCog, FaUser, FaTimes 
} from 'react-icons/fa';

const NAV_ITEMS = [
  { path: '/', label: 'Dashboard', icon: FaChartPie },
  { path: '/monitoring', label: 'Live Monitoring', icon: FaTv },
  { path: '/disease', label: 'Disease Detection', icon: FaLeaf },
  { path: '/weather', label: 'Weather', icon: FaCloudSun },
  { path: '/predictions', label: 'Predictions', icon: FaBrain },
  { path: '/irrigation', label: 'Irrigation', icon: FaWater },
  { path: '/notifications', label: 'Notifications', icon: FaBell },
  { path: '/reports', label: 'Reports', icon: FaFileAlt },
  { path: '/profile', label: 'Profile', icon: FaUser },
  { path: '/settings', label: 'Settings', icon: FaCog },
];

export default function Sidebar({ isOpen, onClose }) {
  return (
    <>
      {/* Mobile Overlay */}
      {isOpen && (
        <div 
          className="fixed inset-0 z-40 bg-black bg-opacity-50 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar Panel */}
      <aside className={`
        fixed top-0 bottom-0 left-0 z-50 flex flex-col w-[260px] 
        bg-white dark:bg-slate-800 border-r border-slate-200 dark:border-slate-700
        transition-transform duration-300 lg:translate-x-0
        ${isOpen ? 'translate-x-0' : '-translate-x-full'}
      `}>
        {/* Brand Header */}
        <div className="flex items-center justify-between h-[70px] px-6 border-b border-slate-200 dark:border-slate-700">
          <div className="flex items-center gap-2">
            <span className="text-xl font-bold text-emerald-500">AgriSmart</span>
            <span className="text-xs px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 dark:bg-emerald-900 dark:text-emerald-100">Pro</span>
          </div>
          <button 
            onClick={onClose}
            className="p-1 rounded-lg lg:hidden hover:bg-slate-100 dark:hover:bg-slate-700"
          >
            <FaTimes className="text-lg" />
          </button>
        </div>

        {/* Navigation Links */}
        <nav className="flex-1 px-4 py-6 overflow-y-auto space-y-1">
          {NAV_ITEMS.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              onClick={() => {
                if (window.innerWidth < 1024) onClose();
              }}
              className={({ isActive }) => `
                flex items-center gap-3 px-4 py-3 rounded-xl font-medium text-sm transition-all duration-200
                ${isActive 
                  ? 'bg-emerald-500 text-white shadow-lg shadow-emerald-500/20' 
                  : 'text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white'}
              `}
            >
              <item.icon className="text-lg flex-shrink-0" />
              <span>{item.label}</span>
            </NavLink>
          ))}
        </nav>

        {/* Sidebar Footer */}
        <div className="p-4 border-t border-slate-200 dark:border-slate-700 text-center text-xs text-slate-400">
          v1.0.0 &copy; AgriSmart
        </div>
      </aside>
    </>
  );
}
