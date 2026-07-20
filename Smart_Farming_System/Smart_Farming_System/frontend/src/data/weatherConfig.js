// Centralized Mock Forecast Configuration for AgriSmart Weather Module

export const weeklyForecast = [
  { day: 'Mon', temp: 28, condition: 'Sunny', rainProbability: 0.1, wind: '12 km/h' },
  { day: 'Tue', temp: 29, condition: 'Clear', rainProbability: 0.0, wind: '9 km/h' },
  { day: 'Wed', temp: 27, condition: 'Partly Cloudy', rainProbability: 0.2, wind: '14 km/h' },
  { day: 'Thu', temp: 26, condition: 'Showers', rainProbability: 0.6, wind: '18 km/h' },
  { day: 'Fri', temp: 25, condition: 'Heavy Rain', rainProbability: 0.8, wind: '22 km/h' },
  { day: 'Sat', temp: 27, condition: 'Cloudy', rainProbability: 0.3, wind: '15 km/h' },
  { day: 'Sun', temp: 28, condition: 'Sunny', rainProbability: 0.1, wind: '10 km/h' }
];

export const cropWeatherAlertThresholds = {
  temp_max: 30, // °C
  temp_min: 18, // °C
  humidity_max: 80, // %
  rain_prob_alert: 0.7 // 70%
};
export default weeklyForecast;
