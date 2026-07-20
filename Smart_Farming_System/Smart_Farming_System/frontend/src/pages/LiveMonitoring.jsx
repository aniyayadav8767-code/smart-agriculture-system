import React, { useState, useEffect } from 'react';
import { sensorService } from '../services/sensorService';
import { deviceStatus } from '../data/deviceStatus';

import WelcomeHeader from '../components/dashboard/WelcomeHeader';
import StatusPanel from '../components/monitoring/StatusPanel';
import SensorCard from '../components/monitoring/SensorCard';
import MonitoringTable from '../components/monitoring/MonitoringTable';
import Card from '../components/ui/Card';
import SectionHeader from '../components/common/SectionHeader';
import Loader from '../components/ui/Loader';
import EmptyState from '../components/ui/EmptyState';
import Button from '../components/ui/Button';

// Reusable charts
import TemperatureChart from '../components/charts/TemperatureChart';
import HumidityChart from '../components/charts/HumidityChart';
import SoilMoistureChart from '../components/charts/SoilMoistureChart';

// Icons
import { FaThermometerHalf, FaTint, FaWater, FaSun, FaCloudShowersHeavy, FaVolumeUp, FaSync } from 'react-icons/fa';

export default function LiveMonitoring() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);
  const [latestReading, setLatestReading] = useState(null);
  const [historyReadings, setHistoryReadings] = useState([]);
  const [chartData, setChartData] = useState([]);

  const nodeId = 'esp8266_chilli_01';

  const fetchMonitoringData = async (isManual = false) => {
    if (isManual) {
      setRefreshing(true);
    } else {
      setError(null);
    }

    try {
      const [latestRes, historyRes] = await Promise.all([
        sensorService.getLatest(nodeId),
        sensorService.getHistory(nodeId, 15)
      ]);

      const latest = latestRes?.data || latestRes;
      const history = historyRes?.data || historyRes;

      setLatestReading(latest);
      setHistoryReadings(history || []);

      // Format historical telemetry data for Recharts (reverse to show older to newer chronological path)
      if (Array.isArray(history) && history.length > 0) {
        const formatted = [...history].reverse().map(item => {
          let timeLabel = '00:00';
          if (item.recorded_at) {
            const date = new Date(item.recorded_at);
            timeLabel = date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
          }
          return {
            time: timeLabel,
            temperature: item.temperature,
            soil_temperature: item.soil_temperature,
            humidity: item.humidity,
            soil_moisture: item.soil_moisture
          };
        });
        setChartData(formatted);
      } else {
        setChartData([]);
      }
      setError(null);
    } catch (err) {
      console.error("Monitoring fetch failure:", err);
      if (!latestReading) {
        setError("Failed to sync node diagnostics. Check server connectivity.");
      }
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchMonitoringData();
    // Setup background interval polling loop
    const interval = setInterval(() => {
      fetchMonitoringData(false);
    }, 30000);

    return () => clearInterval(interval);
  }, []);

  // Loading indicator for first paint
  if (loading && !latestReading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <Loader size="lg" />
        <span className="text-sm font-semibold text-slate-500">Connecting to telemetry node...</span>
      </div>
    );
  }

  // Error state screen
  if (error && !latestReading) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <EmptyState 
          title="Telemetry Connection Failed"
          message={error}
          icon={FaSync}
        />
        <div className="absolute mt-36">
          <Button onClick={() => fetchMonitoringData(true)} variant="primary">
            Retry Connection
          </Button>
        </div>
      </div>
    );
  }

  // Empty state screen
  if (!latestReading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <EmptyState 
          title="No Node Telemetry Available"
          message="Node chili_01 is registered but has not broadcasted telemetry data."
        />
        <Button onClick={() => fetchMonitoringData(true)} variant="primary">
          Check Sync
        </Button>
      </div>
    );
  }

  return (
    <div className="space-y-8 select-none font-sans">
      {/* 1. Welcoming header with manual refresh control */}
      <WelcomeHeader 
        username="Operator" 
        onRefresh={() => fetchMonitoringData(true)}
        refreshing={refreshing}
      />

      {/* 2. Device Diagnostical Status Panel */}
      <StatusPanel statusConfig={deviceStatus} />

      {/* 3. Live Telemetry Metric Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        <SensorCard 
          title="Ambient Temperature"
          value={latestReading.temperature}
          unit="°C"
          status={latestReading.temperature > 30 ? 'High' : latestReading.temperature < 18 ? 'Low' : 'Optimal'}
          icon={FaThermometerHalf}
          badgeType={latestReading.temperature > 30 ? 'danger' : 'optimal'}
        />
        <SensorCard 
          title="Relative Humidity"
          value={latestReading.humidity}
          unit="%"
          status={latestReading.humidity > 80 ? 'High' : 'Optimal'}
          icon={FaTint}
          badgeType={latestReading.humidity > 80 ? 'warning' : 'optimal'}
        />
        <SensorCard 
          title="Soil Moisture"
          value={latestReading.soil_moisture}
          unit="%"
          status={latestReading.soil_moisture < 40 ? 'Dry' : 'Optimal'}
          icon={FaWater}
          badgeType={latestReading.soil_moisture < 40 ? 'danger' : 'optimal'}
        />
        <SensorCard 
          title="Soil Temperature"
          value={latestReading.soil_temperature}
          unit="°C"
          status={latestReading.soil_temperature > 28 ? 'High' : 'Optimal'}
          icon={FaThermometerHalf}
          badgeType={latestReading.soil_temperature > 28 ? 'warning' : 'optimal'}
        />
        <SensorCard 
          title="Light Intensity"
          value={latestReading.light_intensity}
          unit="Lux"
          status="Optimal"
          icon={FaSun}
          badgeType="optimal"
        />
        <SensorCard 
          title="Water Tank Level"
          value={latestReading.water_level}
          unit="%"
          status={latestReading.water_level < 20 ? 'Low Capacity' : 'Optimal'}
          icon={FaCloudShowersHeavy}
          badgeType={latestReading.water_level < 20 ? 'danger' : 'optimal'}
        />
      </div>

      {/* 4. History Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <Card hover className="lg:col-span-2">
          <SectionHeader title="Temperature Analysis" subtitle="Combined ambient and soil trace logs" />
          <TemperatureChart data={chartData} />
        </Card>
        <Card hover>
          <SectionHeader title="Soil Moisture Trends" subtitle="Soil volumetric levels" />
          <SoilMoistureChart data={chartData} />
        </Card>
      </div>

      {/* 5. Historical Data Logs Grid Table */}
      <MonitoringTable history={historyReadings} />
    </div>
  );
}
