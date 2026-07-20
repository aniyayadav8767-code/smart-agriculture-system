// Centralized Mock Data for AgriSmart IoT Dashboard

export const telemetrySummary = {
  temperature: { value: 26.4, unit: '°C', status: 'Optimal', change: '+0.2°C since last hour' },
  humidity: { value: 65.2, unit: '%', status: 'Optimal', change: '-1.5% since last hour' },
  soilMoisture: { value: 52.8, unit: '%', status: 'Optimal', change: '+3.1% since watering' },
  lightIntensity: { value: 850, unit: 'Lux', status: 'Optimal', change: '+50 Lux since last hour' },
  pumpStatus: { state: 'STOP', node_id: 'esp8266_chilli_01', source: 'AUTOMATIC' },
  cropHealth: { status: 'Optimal', active_infections_count: 0 },
  weather: { temp: 28.0, condition: 'Partly Cloudy', rain_probability: 0.1 },
  alerts: { count: 2 }
};

export const currentWeather = {
  temp: 28.0,
  humidity: 64,
  condition_desc: 'Partly Cloudy',
  rain_probability: 0.1,
  pressure: 1012,
  wind_speed: '12 km/h'
};

export const cropHealthDiagnosis = {
  disease_name: 'Cercospora Leaf Spot',
  confidence: 94.2,
  status: 'Resolved',
  detected_at: '2026-07-19 09:30:00',
  recommendation: 'Apply organic copper-based fungicide spray. Keep foliage dry by using drip irrigation instead of overhead watering.',
  image_url: 'https://images.unsplash.com/photo-1592150621744-aca64f48394a?q=80&w=300&auto=format&fit=crop'
};

export const recentAlerts = [
  { id: 1, title: 'Low Soil Moisture Warning', message: 'Node chilli_01 registered soil moisture of 32% (Limit: 40%). Triggering pump recommended.', type: 'WARNING', time: '10 mins ago' },
  { id: 2, title: 'High Ambient Temp Alert', message: 'Ambient temperature reached 31.2°C (Limit: 30°C). Shade activation recommended.', type: 'ALERT', time: '1 hour ago' },
  { id: 3, title: 'Water Tank Supply Low', message: 'Main supply tank capacity fell to 18% (Limit: 20%). Refill immediately.', type: 'ALERT', time: '3 hours ago' }
];

export const recentActivity = [
  { id: 1, message: 'Sensor readings ingested from node chilli_01', type: 'INFO', time: 'Just now' },
  { id: 2, message: 'Irrigation pump started automatically (Source: Rule Engine)', type: 'SUCCESS', time: '30 mins ago' },
  { id: 3, message: 'Irrigation pump stopped automatically after 120s run', type: 'SUCCESS', time: '32 mins ago' },
  { id: 4, message: 'User admin successfully logged in', type: 'INFO', time: '2 hours ago' },
  { id: 5, message: 'Crop leaf health photo uploaded by User: admin', type: 'INFO', time: '3 hours ago' }
];

export const sensorHistory = [
  { time: '08:00', temperature: 24.2, soil_temperature: 21.0, humidity: 62.0, soil_moisture: 48.0 },
  { time: '09:00', temperature: 25.1, soil_temperature: 21.4, humidity: 64.0, soil_moisture: 47.5 },
  { time: '10:00', temperature: 26.8, soil_temperature: 22.1, humidity: 65.5, soil_moisture: 46.8 },
  { time: '11:00', temperature: 27.5, soil_temperature: 22.8, humidity: 66.0, soil_moisture: 55.2 },
  { time: '12:00', temperature: 28.2, soil_temperature: 23.0, humidity: 65.2, soil_moisture: 54.0 },
  { time: '13:00', temperature: 26.4, soil_temperature: 22.0, humidity: 65.2, soil_moisture: 52.8 }
];

export const pumpActivityHistory = [
  { day: 'Mon', duration: 180 },
  { day: 'Tue', duration: 240 },
  { day: 'Wed', duration: 120 },
  { day: 'Thu', duration: 300 },
  { day: 'Fri', duration: 150 },
  { day: 'Sat', duration: 90 },
  { day: 'Sun', duration: 210 }
];
