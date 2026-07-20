import React, { useState } from 'react';
import Sidebar from '../components/layout/Sidebar';
import Navbar from '../components/layout/Navbar';
import Footer from '../components/layout/Footer';

export default function MainLayout({ children }) {
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900 transition-colors duration-200">
      {/* Sidebar Navigation */}
      <Sidebar 
        isOpen={sidebarOpen} 
        onClose={() => setSidebarOpen(false)} 
      />

      {/* Main Content Area Wrapper */}
      <div className="flex flex-col min-h-screen lg:pl-[260px]">
        {/* Top Navbar */}
        <Navbar 
          onMenuToggle={() => setSidebarOpen(!sidebarOpen)} 
        />

        {/* View Main Content */}
        <main className="flex-1 p-6 overflow-y-auto">
          <div className="container mx-auto">
            {children}
          </div>
        </main>

        {/* Bottom Footer */}
        <Footer />
      </div>
    </div>
  );
}
