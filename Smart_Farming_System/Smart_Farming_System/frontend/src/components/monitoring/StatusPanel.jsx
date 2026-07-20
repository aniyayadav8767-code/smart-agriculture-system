import React from 'react';
import Card from '../ui/Card';
import SectionHeader from '../common/SectionHeader';
import StatusBadge from '../common/StatusBadge';
import { FaWifi, FaBatteryThreeQuarters, FaMicrochip, FaNetworkWired } from 'react-icons/fa';

export default function StatusPanel({ statusConfig }) {
  return (
    <Card hover className="h-full">
      <SectionHeader 
        title="Node Diagnostics" 
        subtitle={`ID: ${statusConfig.node_id}`} 
      />

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        {/* Node Status */}
        <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-750/30 border border-slate-100 dark:border-slate-700/50 flex flex-col justify-between min-h-[100px]">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-[10px] font-bold uppercase tracking-wider">Node Status</span>
            <FaNetworkWired className="text-sm" />
          </div>
          <div className="mt-2 flex items-center justify-between">
            <span className="text-sm font-bold text-slate-700 dark:text-slate-200">System</span>
            <StatusBadge status={statusConfig.status} type={statusConfig.status === 'Active' ? 'optimal' : 'danger'} />
          </div>
        </div>

        {/* ESP8266 Connected */}
        <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-750/30 border border-slate-100 dark:border-slate-700/50 flex flex-col justify-between min-h-[100px]">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-[10px] font-bold uppercase tracking-wider">ESP8266</span>
            <FaMicrochip className="text-sm" />
          </div>
          <div className="mt-2 flex items-center justify-between">
            <span className="text-sm font-bold text-slate-700 dark:text-slate-200">Hardware</span>
            <StatusBadge status={statusConfig.esp8266_status} type={statusConfig.esp8266_status === 'Connected' ? 'optimal' : 'danger'} />
          </div>
        </div>

        {/* WiFi Signal strength */}
        <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-750/30 border border-slate-100 dark:border-slate-700/50 flex flex-col justify-between min-h-[100px]">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-[10px] font-bold uppercase tracking-wider">WiFi Signal</span>
            <FaWifi className="text-sm" />
          </div>
          <div className="mt-2">
            <span className="text-base font-extrabold text-slate-800 dark:text-white block">
              {statusConfig.wifi_signal}
            </span>
            <span className="text-[10px] text-slate-450 dark:text-slate-400">
              Quality: {statusConfig.wifi_percentage}%
            </span>
          </div>
        </div>

        {/* Battery Level percentage */}
        <div className="p-4 rounded-2xl bg-slate-50 dark:bg-slate-750/30 border border-slate-100 dark:border-slate-700/50 flex flex-col justify-between min-h-[100px]">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-[10px] font-bold uppercase tracking-wider">Battery Level</span>
            <FaBatteryThreeQuarters className="text-sm" />
          </div>
          <div className="mt-2">
            <span className="text-base font-extrabold text-slate-800 dark:text-white block">
              {statusConfig.battery_level}
            </span>
            <span className="text-[10px] text-slate-450 dark:text-slate-400">
              Voltage: {statusConfig.battery_voltage}
            </span>
          </div>
        </div>
      </div>

      <div className="flex flex-wrap gap-x-6 gap-y-2 mt-4 pt-4 border-t border-slate-100 dark:border-slate-700/50 text-[11px] text-slate-400">
        <span>IP: <strong className="text-slate-500 dark:text-slate-350">{statusConfig.ip_address}</strong></span>
        <span>Firmware: <strong className="text-slate-500 dark:text-slate-350">{statusConfig.firmware_version}</strong></span>
        <span>Last Broadcast: <strong className="text-emerald-500">{statusConfig.last_broadcast}</strong></span>
      </div>
    </Card>
  );
}
