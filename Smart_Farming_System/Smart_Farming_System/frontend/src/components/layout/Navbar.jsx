import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { FaBars, FaSun, FaMoon, FaBell, FaSignOutAlt, FaUser } from 'react-icons/fa';

export default function Navbar({ onMenuToggle }) {
  const navigate = useNavigate();
  const [darkMode, setDarkMode] = useState(false);
  const [showProfileMenu, setShowProfileMenu] = useState(false);

  // Initialize theme choice
  useEffect(() => {
    const isDark = localStorage.getItem('theme') === 'dark' || 
      (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches);
    setDarkMode(isDark);
    if (isDark) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, []);

  const toggleTheme = () => {
    const nextDark = !darkMode;
    setDarkMode(nextDark);
    if (nextDark) {
      document.documentElement.classList.add('dark');
      localStorage.setItem('theme', 'dark');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('theme', 'light');
    }
  };

  const handleLogout = () => {
    // Session logout mock for now, redirects to login placeholder
    navigate('/login');
  };

  return (
    <header className="sticky top-0 z-30 flex items-center justify-between h-[70px] px-6 bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700">
      {/* Left side: Hamburger Toggle & Title */}
      <div className="flex items-center gap-4">
        <button 
          onClick={onMenuToggle}
          className="p-2 rounded-lg lg:hidden hover:bg-slate-100 dark:hover:bg-slate-700"
        >
          <FaBars className="text-xl" />
        </button>
        <h1 className="text-lg font-semibold text-slate-800 dark:text-white hidden md:block">
          IoT Smart Agriculture Center
        </h1>
      </div>

      {/* Right side: Tools, Alerts & Profiles */}
      <div className="flex items-center gap-4">
        {/* Dark/Light mode toggle */}
        <button 
          onClick={toggleTheme}
          className="p-2 rounded-xl bg-slate-50 dark:bg-slate-700 hover:bg-slate-100 dark:hover:bg-slate-600 transition-colors"
          title="Toggle Dark Mode"
        >
          {darkMode ? <FaSun className="text-amber-400" /> : <FaMoon className="text-slate-500" />}
        </button>

        {/* Alerts Bell (Link to notification logs) */}
        <Link 
          to="/notifications" 
          className="relative p-2 rounded-xl bg-slate-50 dark:bg-slate-700 hover:bg-slate-100 dark:hover:bg-slate-600 transition-colors"
          title="Notifications"
        >
          <FaBell className="text-slate-500 dark:text-slate-300" />
          <span className="absolute top-1 right-1 w-2.5 h-2.5 bg-rose-500 rounded-full animate-pulse" />
        </Link>

        {/* Profile Dropdown */}
        <div className="relative">
          <button 
            onClick={() => setShowProfileMenu(!showProfileMenu)}
            className="flex items-center gap-2 p-1.5 rounded-xl hover:bg-slate-100 dark:hover:bg-slate-700"
          >
            <div className="flex items-center justify-center w-8 h-8 rounded-lg bg-emerald-500 text-white font-semibold">
              O
            </div>
          </button>

          {showProfileMenu && (
            <>
              <div 
                className="fixed inset-0 z-40" 
                onClick={() => setShowProfileMenu(false)}
              />
              <div className="absolute right-0 mt-2 w-48 bg-white dark:bg-slate-700 border border-slate-200 dark:border-slate-600 rounded-2xl shadow-xl z-50 overflow-hidden">
                <Link 
                  to="/profile"
                  onClick={() => setShowProfileMenu(false)}
                  className="flex items-center gap-2 px-4 py-3 text-sm text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-600"
                >
                  <FaUser className="text-slate-400" />
                  <span>My Profile</span>
                </Link>
                <button 
                  onClick={() => {
                    setShowProfileMenu(false);
                    handleLogout();
                  }}
                  className="w-full flex items-center gap-2 px-4 py-3 text-sm text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-950/20 text-left border-t border-slate-150 dark:border-slate-600"
                >
                  <FaSignOutAlt />
                  <span>Sign Out</span>
                </button>
              </div>
            </>
          )}
        </div>
      </div>
    </header>
  );
}
