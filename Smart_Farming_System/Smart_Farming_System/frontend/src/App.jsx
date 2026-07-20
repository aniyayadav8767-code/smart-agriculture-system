import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import MainLayout from './layouts/MainLayout';

// Pages placeholders
import Dashboard from './pages/Dashboard';
import LiveMonitoring from './pages/LiveMonitoring';
import DiseaseDetection from './pages/DiseaseDetection';
import Weather from './pages/Weather';
import PredictiveAnalytics from './pages/PredictiveAnalytics';
import Irrigation from './pages/Irrigation';
import Notifications from './pages/Notifications';
import Reports from './pages/Reports';
import Settings from './pages/Settings';
import Profile from './pages/Profile';
import Login from './pages/Login';

// Layout wrapper helper
const WrapLayout = ({ Component }) => {
  return (
    <MainLayout>
      <Component />
    </MainLayout>
  );
};

export default function App() {
  return (
    <Router>
      <Routes>
        {/* Standalone full-screen auth route */}
        <Route path="/login" element={<Login />} />

        {/* Console layout dashboard routes */}
        <Route path="/" element={<WrapLayout Component={Dashboard} />} />
        <Route path="/monitoring" element={<WrapLayout Component={LiveMonitoring} />} />
        <Route path="/disease" element={<WrapLayout Component={DiseaseDetection} />} />
        <Route path="/weather" element={<WrapLayout Component={Weather} />} />
        <Route path="/predictions" element={<WrapLayout Component={PredictiveAnalytics} />} />
        <Route path="/irrigation" element={<WrapLayout Component={Irrigation} />} />
        <Route path="/notifications" element={<WrapLayout Component={Notifications} />} />
        <Route path="/reports" element={<WrapLayout Component={Reports} />} />
        <Route path="/profile" element={<WrapLayout Component={Profile} />} />
        <Route path="/settings" element={<WrapLayout Component={Settings} />} />

        {/* Fallback route redirecting to login */}
        <Route path="*" element={<Login />} />
      </Routes>
    </Router>
  );
}
