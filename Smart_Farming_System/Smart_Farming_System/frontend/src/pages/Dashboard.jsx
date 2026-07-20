import React, { useState, useEffect } from 'react';
import { dashboardService } from '../services/dashboardService';
import { sensorService } from '../services/sensorService';

import WelcomeHeader from '../components/dashboard/WelcomeHeader';
import SummaryCard from '../components/dashboard/SummaryCard';
import WeatherWidget from '../components/dashboard/WeatherWidget';
import CropHealthWidget from '../components/dashboard/CropHealthWidget';
import QuickActions from '../components/dashboard/QuickActions';
import AlertsPanel from '../components/dashboard/AlertsPanel';
import ActivityPanel from '../components/dashboard/ActivityPanel';
import Card from '../components/ui/Card';
import SectionHeader from '../components/common/SectionHeader';
import Loader from '../components/ui/Loader';
import EmptyState from '../components/ui/EmptyState';
import Button from '../components/ui/Button';

// Reusable charts
import TemperatureChart from '../components/charts/TemperatureChart';
import HumidityChart from '../components/charts/HumidityChart';
import SoilMoistureChart from '../components/charts/SoilMoistureChart';
import PumpActivityChart from '../components/charts/PumpActivityChart';

// Icons
import { FaThermometerHalf, FaTint, FaWater, FaSun, FaPowerOff, FaHeartbeat, FaCloud, FaBell, FaSync } from 'react-icons/fa';

export default function Dashboard() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);
  const [summaryData, setSummaryData] = useState(null);
  const [historyData, setHistoryData] = useState([]);
  
  const nodeId = 'esp8266_chilli_01';

  const fetchDashboardData = async (isManual = false) => {
    if (isManual) {
      setRefreshing(true);
    } else {
      setError(null);
    }

    try {
      const [summaryRes, historyRes] = await Promise.all([
        dashboardService.getSummary(nodeId),
        sensorService.getHistory(nodeId, 12) // Fetch last 12 records
      ]);

      // Flask API wraps payloads in a {status: "success", data: ...} structure
      const summary = summaryRes?.data || summaryRes;
      const history = historyRes?.data || historyRes;

      setSummaryData(summary);

      // Format historical telemetry datasets for Recharts
      if (Array.isArray(history) && history.length > 0) {
        // Reverse array to render chronologically from left (older) to right (newer)
        const formatted = [...history].reverse().map(item => {
          let timeLabel = '00:00';
          if (item.recorded_at) {
            // Extracts HH:MM from timestamp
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
        setHistoryData(formatted);
      } else {
        setHistoryData([]);
      }
      setError(null);
    } catch (err) {
      console.error("API Fetch Error:", err);
      // Keep previous data if auto-refresh fails, only show error if first fetch fails
      if (!summaryData) {
        setError("Unable to sync telemetry node. Check server connection.");
      }
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchDashboardData();
    // Auto-refresh polling loop every 30 seconds
    const interval = setInterval(() => {
      fetchDashboardData(false);
    }, 30000);

    return () => clearInterval(interval);
  }, []);

  // Loading indicator for first paint
  if (loading && !summaryData) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <Loader size="lg" />
        <span className="text-sm font-semibold text-slate-500">Querying AgriSmart IoT node...</span>
      </div>
    );
  }

  // Error state indicator
  if (error && !summaryData) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <EmptyState 
          title="Telemetry Sync Offline"
          message={error}
          icon={FaSync}
        />
        <div className="absolute mt-36">
          <Button onClick={() => fetchDashboardData(true)} variant="primary">
            Retry Connection
          </Button>
        </div>
      </div>
    );
  }

  // Empty state fallback (no node metrics)
  if (!summaryData || !summaryData.sensors) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <EmptyState 
          title="No Sensor Nodes Active"
          message="There are no registered sensor nodes logging telemetry data in this farm grid."
        />
        <Button onClick={() => fetchDashboardData(true)} variant="primary">
          Check Status
        </Button>
      </div>
    );
  }

  // Extract variables with defaults
  const sensors = summaryData.sensors || {};
  const weather = summaryData.weather || {
    temp: 28.0,
    humidity: 60.0,
    condition_desc: 'Sunny',
    rain_probability: 0.0,
    pressure: 1013.0
  };
  const cropHealth = summaryData.crop_health || {
    status: 'Optimal',
    active_infections_count: 0,
    active_infections: []
  };
  
  // Format top crop diagnosis preview
  const defaultDiagnosis = {
    disease_name: 'No Pathogen Detected',
    confidence: 100,
    status: 'Optimal',
    detected_at: 'N/A',
    recommendation: 'AgriSmart scanner registered nominal leaf features. Maintain irrigation schedules.',
    image_url: 'https://images.unsplash.com/photo-1592417817098-8f3d6eb19675?q=80&w=200&auto=format&fit=crop'
  };
  const leafDiagnosis = cropHealth.active_infections?.[0] || defaultDiagnosis;

  // Build pump mock history (7-day activity metrics)
  const pumpHistory = [
    { day: 'Mon', duration: 180 },
    { day: 'Tue', duration: 240 },
    { day: 'Wed', duration: 120 },
    { day: 'Thu', duration: 300 },
    { day: 'Fri', duration: 150 },
    { day: 'Sat', duration: 90 },
    { day: 'Sun', duration: 210 }
  ];

  // Hardcoded audit history for console log preview
  const mockActivity = [
    { id: 1, message: 'Sensor readings ingested from node chilli_01', type: 'INFO', time: 'Just now' },
    { id: 2, message: 'Irrigation pump started automatically (Source: Rule Engine)', type: 'SUCCESS', time: '30 mins ago' },
    { id: 3, message: 'Irrigation pump stopped automatically after 120s run', type: 'SUCCESS', time: '32 mins ago' },
    { id: 4, message: 'User admin successfully logged in', type: 'INFO', time: '2 hours ago' },
    { id: 5, message: 'Crop leaf health photo uploaded by User: admin', type: 'INFO', time: '3 hours ago' }
  ];

  return (
    <div className="space-y-8 select-none font-sans">
      {/* 1. Welcome Header with manual refresh callback */}
      <WelcomeHeader 
        username="Administrator" 
        onRefresh={() => fetchDashboardData(true)} 
        refreshing={refreshing}
      />

      {/* 2. Telemetry Summary Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <SummaryCard 
          title="Ambient Temp"
          value={sensors.temperature}
          unit="°C"
          status={sensors.temperature > 30 ? 'High' : sensors.temperature < 18 ? 'Low' : 'Optimal'}
          change={sensors.temperature > 30 ? 'Heat stress warning' : 'Normal range'}
          icon={FaThermometerHalf}
          badgeType={sensors.temperature > 30 ? 'danger' : 'optimal'}
        />
        <SummaryCard 
          title="Relative Humidity"
          value={sensors.humidity}
          unit="%"
          status={sensors.humidity > 80 ? 'High' : 'Optimal'}
          change={sensors.humidity > 80 ? 'Outbreak risk raised' : 'Normal range'}
          icon={FaTint}
          badgeType={sensors.humidity > 80 ? 'warning' : 'optimal'}
        />
        <SummaryCard 
          title="Soil Moisture"
          value={sensors.soil_moisture}
          unit="%"
          status={sensors.soil_moisture < 40 ? 'Dry' : 'Optimal'}
          change={sensors.soil_moisture < 40 ? 'Needs watering' : 'Optimal moisture'}
          icon={FaWater}
          badgeType={sensors.soil_moisture < 40 ? 'danger' : 'optimal'}
        />
        <SummaryCard 
          title="Light Intensity"
          value={sensors.light_intensity}
          unit="Lux"
          status="Optimal"
          change="Photosynthesis level optimal"
          icon={FaSun}
          badgeType="optimal"
        />
        
        <SummaryCard 
          title="Pump Status"
          value={summaryData.pump_status}
          unit=""
          status={summaryData.pump_status === 'START' ? 'Active' : 'Offline'}
          change="Last state change 30m ago"
          icon={FaPowerOff}
          badgeType={summaryData.pump_status === 'START' ? 'info' : 'secondary'}
        />
        <SummaryCard 
          title="Crop Health"
          value={cropHealth.status}
          unit=""
          status={`${cropHealth.active_infections_count} active`}
          change="Green Chilli field grid"
          icon={FaHeartbeat}
          badgeType={cropHealth.status === 'Optimal' ? 'optimal' : 'warning'}
        />
        <SummaryCard 
          title="Forecast"
          value={weather.temp}
          unit="°C"
          status={weather.condition_desc}
          change={`Rain Prob: ${Math.round(weather.rain_probability * 100)}%`}
          icon={FaCloud}
          badgeType="info"
        />
        <SummaryCard 
          title="Warnings"
          value={summaryData.alerts?.length || 0}
          unit="Active"
          status={summaryData.alerts?.length > 0 ? 'Critical' : 'Nominal'}
          change="Sync check completed"
          icon={FaBell}
          badgeType={summaryData.alerts?.length > 0 ? 'danger' : 'optimal'}
        />
      </div>

      {/* 3. Weather, Crop health, and Quick actions Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <WeatherWidget weather={weather} />
        <CropHealthWidget diagnosis={leafDiagnosis} />
        <QuickActions />
      </div>

      {/* 4. Analytics Historical Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card hover>
          <SectionHeader title="Temperature Analysis" subtitle="Telemetry history trend" />
          <TemperatureChart data={historyData} />
        </Card>
        <Card hover>
          <SectionHeader title="Soil Moisture Trends" subtitle="Telemetry history trend" />
          <SoilMoistureChart data={historyData} />
        </Card>
        <Card hover>
          <SectionHeader title="Atmospheric Humidity Trends" subtitle="Telemetry history trend" />
          <HumidityChart data={historyData} />
        </Card>
        <Card hover>
          <SectionHeader title="Pump Usage History" subtitle="Watering durations per day" />
          <PumpActivityChart data={pumpHistory} />
        </Card>
      </div>

      {/* 5. Logs & Activity Panels Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <AlertsPanel alerts={summaryData.alerts || []} />
        <ActivityPanel activities={mockActivity} />
      </div>
    </div>
  );
}
