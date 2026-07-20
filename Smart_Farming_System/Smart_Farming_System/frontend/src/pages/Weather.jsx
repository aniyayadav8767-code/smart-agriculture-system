import React, { useState, useEffect } from 'react';
import { weatherService } from '../services/weatherService';
import { weeklyForecast } from '../data/weatherConfig';

import WelcomeHeader from '../components/dashboard/WelcomeHeader';
import CurrentWeatherCard from '../components/weather/CurrentWeatherCard';
import ForecastCard from '../components/weather/ForecastCard';
import WeatherSummary from '../components/weather/WeatherSummary';
import WeatherCharts from '../components/weather/WeatherCharts';
import WeatherHistoryTable from '../components/weather/WeatherHistoryTable';
import Loader from '../components/ui/Loader';
import EmptyState from '../components/ui/EmptyState';
import Button from '../components/ui/Button';

import { FaSync } from 'react-icons/fa';

export default function Weather() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);
  const [currentWeather, setCurrentWeather] = useState(null);
  const [weatherHistory, setWeatherHistory] = useState([]);
  const [chartData, setChartData] = useState([]);

  const fetchWeatherData = async (isManual = false) => {
    if (isManual) {
      setRefreshing(true);
    } else {
      setError(null);
    }

    try {
      const [latestRes, historyRes] = await Promise.all([
        weatherService.getLatest(),
        weatherService.getHistory(15)
      ]);

      const latest = latestRes?.data || latestRes;
      const history = historyRes?.data || historyRes;

      setCurrentWeather(latest);
      setWeatherHistory(history || []);

      // Format historical weather dataset for Recharts
      if (Array.isArray(history) && history.length > 0) {
        // Reverse array to trace chronologically older to newer (left-to-right)
        const formatted = [...history].reverse().map(item => {
          let timeLabel = '00:00';
          if (item.fetched_at) {
            const date = new Date(item.fetched_at);
            timeLabel = date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
          }
          return {
            time: timeLabel,
            temp: item.temp,
            humidity: item.humidity,
            rain_probability: Math.round(item.rain_probability * 100), // convert 0-1 to percentage 0-100
            pressure: item.pressure
          };
        });
        setChartData(formatted);
      } else {
        setChartData([]);
      }
      setError(null);
    } catch (err) {
      console.error("Weather fetch failure:", err);
      if (!currentWeather) {
        setError("Unable to sync weather data feed. Check server connectivity.");
      }
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchWeatherData();
    // Auto-refresh weather variables every 30 seconds
    const interval = setInterval(() => {
      fetchWeatherData(false);
    }, 30000);

    return () => clearInterval(interval);
  }, []);

  // Loading screen for first paint
  if (loading && !currentWeather) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <Loader size="lg" />
        <span className="text-sm font-semibold text-slate-500">Connecting to weather proxy feed...</span>
      </div>
    );
  }

  // Error screen
  if (error && !currentWeather) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <EmptyState 
          title="Weather Feed Unavailable"
          message={error}
          icon={FaSync}
        />
        <div className="absolute mt-36">
          <Button onClick={() => fetchWeatherData(true)} variant="primary">
            Retry Connection
          </Button>
        </div>
      </div>
    );
  }

  // Empty state screen (empty database logs)
  if (!currentWeather) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <EmptyState 
          title="No Weather Logs Logged"
          message="There are no meteorological records registered in the farm database."
        />
        <Button onClick={() => fetchWeatherData(true)} variant="primary">
          Check Sync
        </Button>
      </div>
    );
  }

  return (
    <div className="space-y-8 select-none font-sans">
      {/* 1. Welcoming header with refresh trigger */}
      <WelcomeHeader 
        username="Operator" 
        onRefresh={() => fetchWeatherData(true)}
        refreshing={refreshing}
      />

      {/* 2. Current Conditions and Summary Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <CurrentWeatherCard weather={currentWeather} />
        </div>
        <div>
          <WeatherSummary weather={currentWeather} />
        </div>
      </div>

      {/* 3. 7-Day Weekly Forecast */}
      <ForecastCard forecast={weeklyForecast} />

      {/* 4. Analytics Historical Charts */}
      <WeatherCharts data={chartData} />

      {/* 5. Historical Logs Table */}
      <WeatherHistoryTable history={weatherHistory} />
    </div>
  );
}
