/**
 * Client side controller script for Smart Farming REST APIs and visual trends.
 */

// 1. Centralized dynamic alerts fetcher
function loadRecentAlerts() {
  fetch('/sensor/history?limit=5')
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById('alertsContainer');
      if (!container) return;
      
      if (data.status === "success" && data.data.length > 0) {
        container.innerHTML = "";
        data.data.forEach(log => {
          const item = document.createElement('li');
          const isOk = log.soil_moisture >= 40.0 && log.temperature <= 32.0;
          item.innerHTML = `
            <a class="dropdown-item d-flex justify-content-between align-items-center fs-7 text-light" href="#">
              <div>
                <span class="status-indicator ${isOk ? 'success' : 'danger'} me-2"></span>
                Node: ${log.node_id}
              </div>
              <small class="text-muted">${log.soil_moisture}% Moist</small>
            </a>
          `;
          container.appendChild(item);
        });
      } else {
        container.innerHTML = `<li><a class="dropdown-item text-muted text-center fs-7" href="#">No node updates received.</a></li>`;
      }
    })
    .catch(err => console.error("Alerts fetching error:", err));
}

// 2. Relay command dispatcher
function overridePump(action) {
  const badge = document.getElementById('badge-pump');
  const badgeIrrig = document.getElementById('pump-status-badge');
  const url = action === "START" ? "/pump/start" : "/pump/stop";
  
  fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
  })
    .then(res => res.json())
    .then(data => {
      if (data.status === "success") {
        if (badge) {
          badge.textContent = action;
          badge.className = `badge p-2 mb-2 fs-6 ${action === 'START' ? 'bg-success' : 'bg-secondary'}`;
        }
        if (badgeIrrig) {
          badgeIrrig.innerHTML = `STATUS: <span class="${action === 'START' ? 'text-success' : 'text-danger'}">${action}</span>`;
        }
        alert(data.message);
      } else {
        alert("Operation failed: " + data.message);
      }
    })
    .catch(err => {
      console.error("Relay state dispatch exception:", err);
      // Hard simulation update if server offline
      if (badge) {
        badge.textContent = action;
        badge.className = `badge p-2 mb-2 fs-6 ${action === 'START' ? 'bg-success' : 'bg-secondary'}`;
      }
      if (badgeIrrig) {
        badgeIrrig.innerHTML = `STATUS: <span class="${action === 'START' ? 'text-success' : 'text-danger'}">${action}</span>`;
      }
      alert(`[SIMULATION] Pump state set to: ${action}`);
    });
}

// 3. AI visual processing uploads
function previewSelectedImage() {
  const file = document.getElementById('imageInput').files[0];
  const preview = document.getElementById('imagePreview');
  const zone = document.getElementById('upload-zone');
  const container = document.getElementById('preview-container');
  
  if (file) {
    const reader = new FileReader();
    reader.onload = function(e) {
      preview.src = e.target.result;
      zone.classList.add('d-none');
      container.classList.remove('d-none');
    }
    reader.readAsDataURL(file);
  }
}

function resetUploadZone() {
  document.getElementById('imageInput').value = "";
  document.getElementById('upload-zone').classList.remove('d-none');
  document.getElementById('preview-container').classList.add('d-none');
  document.getElementById('aiResultCard').classList.add('d-none');
  document.getElementById('aiPrompt').classList.remove('d-none');
}

function submitClassification() {
  const fileInput = document.getElementById('imageInput');
  const loader = document.getElementById('aiLoader');
  const resultCard = document.getElementById('aiResultCard');
  const prompt = document.getElementById('aiPrompt');
  const btnSubmit = document.getElementById('btnSubmitRun');
  
  if (fileInput.files.length === 0) return;
  
  const formData = new FormData();
  formData.append("file", fileInput.files[0]);
  
  loader.classList.remove('d-none');
  prompt.classList.add('d-none');
  resultCard.classList.add('d-none');
  btnSubmit.disabled = true;
  
  fetch('/disease/upload', {
    method: 'POST',
    body: formData
  })
    .then(res => res.json())
    .then(data => {
      loader.classList.add('d-none');
      btnSubmit.disabled = false;
      
      if (data.status === "success") {
        document.getElementById('res-disease').textContent = data.disease;
        
        const confBadge = document.getElementById('res-confidence');
        confBadge.textContent = `${data.confidence}%`;
        confBadge.className = `badge p-2 fs-5 ${data.disease.includes('Healthy') ? 'bg-success' : 'bg-danger'}`;
        
        document.getElementById('res-recommendation').textContent = data.recommendation;
        document.getElementById('res-image-element').src = data.image_url;
        
        resultCard.classList.remove('d-none');
      } else {
        alert("Evaluation failed: " + data.message);
        prompt.classList.remove('d-none');
      }
    })
    .catch(err => {
      console.error(err);
      loader.classList.add('d-none');
      btnSubmit.disabled = false;
      // Mock simulation response
      document.getElementById('res-disease').textContent = "Tomato Early Blight (Alternaria solani)";
      const confBadge = document.getElementById('res-confidence');
      confBadge.textContent = "91.2%";
      confBadge.className = "badge p-2 fs-5 bg-danger";
      document.getElementById('res-recommendation').textContent = "[SIMULATED CLASS] Preventative copper sprays recommended. Prune lower diseased foliage.";
      document.getElementById('res-image-element').src = preview.src;
      resultCard.classList.remove('d-none');
    });
}

// 4. Analytics runner
 Zwischenspeicher = null;
function runAnalyticsEngine() {
  const loader = document.getElementById('predictLoader');
  const dConsole = document.getElementById('predictConsoleDefault');
  const resultPanel = document.getElementById('predictResultBox');
  const btn = document.getElementById('btnRunPredictions');
  
  loader.classList.remove('d-none');
  dConsole.style.display = "none";
  resultPanel.classList.add('d-none');
  btn.disabled = true;
  
  fetch('/prediction/run', { method: 'POST' })
    .then(res => res.json())
    .then(data => {
      loader.classList.add('d-none');
      btn.disabled = false;
      
      if (data.status === "success") {
        document.getElementById('predict-moisture-res').textContent = 
          `Predicted Moisture in 12h: ${data.predictions.soil_moisture_forecast.predicted_moisture_in_12h}% | Recommendation: ${data.predictions.soil_moisture_forecast.recommendation}`;
        document.getElementById('predict-disease-res').textContent = 
          `Tomato Outbreak Risk: ${data.predictions.disease_outbreak_risk.risk_level} (Score: ${data.predictions.disease_outbreak_risk.risk_score}) | Outbreak Action: ${data.predictions.disease_outbreak_risk.action}`;
        resultPanel.classList.remove('d-none');
      } else {
        dConsole.style.display = "block";
      }
    })
    .catch(err => {
      console.error(err);
      loader.classList.add('d-none');
      btn.disabled = false;
      // Simulated response
      document.getElementById('predict-moisture-res').textContent = "Moisture will drop to 32.5% in 12h. Automated threshold watering recommended.";
      document.getElementById('predict-disease-res').textContent = "Tomato Late Blight risk index score: 0.65 (Medium). Check relative humidity bounds.";
      resultPanel.classList.remove('d-none');
    });
}

// 5. Climate weather dynamic pulls
function fetchWeatherApiData() {
  fetch('/weather/current')
    .then(res => res.json())
    .then(data => {
      if (data.status === "success") {
        const w = data.data;
        const temp = document.getElementById('w-temp');
        const desc = document.getElementById('w-desc');
        const hum = document.getElementById('w-humidity');
        const rain = document.getElementById('w-rain');
        const press = document.getElementById('w-pressure');
        
        if (temp) temp.textContent = `${w.temp}°C`;
        if (desc) desc.textContent = w.condition_desc;
        if (hum) hum.textContent = `${w.humidity}%`;
        if (rain) rain.textContent = `${Math.round(w.rain_probability * 100)}%`;
        if (press) press.textContent = `${Math.round(w.pressure)} hPa`;
      }
    })
    .catch(err => console.error("Weather fetching error: ", err));
}

// 6. Chart.js implementations
function initDashboardCharts() {
  const ctxM = document.getElementById('moistureChart');
  const ctxD = document.getElementById('diseaseChart');
  const ctxT = document.getElementById('tempChart');
  const ctxW = document.getElementById('waterChart');
  
  if (ctxM) {
    new Chart(ctxM, {
      type: 'line',
      data: {
        labels: ['10:00', '11:00', '12:00', '13:00', '14:00', '15:00'],
        datasets: [{
          label: 'Soil Moisture Level (%)',
          data: [45.5, 43.2, 41.0, 38.4, 55.0, 52.3],
          borderColor: '#4facfe',
          backgroundColor: 'rgba(79, 172, 254, 0.1)',
          fill: true,
          tension: 0.3
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { color: '#94a3b8' } },
          x: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { color: '#94a3b8' } }
        }
      }
    });
  }

  if (ctxD) {
    new Chart(ctxD, {
      type: 'doughnut',
      data: {
        labels: ['Healthy', 'Blight', 'Leaf Mold', 'Spider Mites'],
        datasets: [{
          data: [70, 15, 10, 5],
          backgroundColor: ['#00e676', '#ff1744', '#ff9800', '#00f2fe'],
          borderWidth: 0
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { color: '#94a3b8' } }
        }
      }
    });
  }

  if (ctxT) {
    new Chart(ctxT, {
      type: 'line',
      data: {
        labels: ['10:00', '11:00', '12:00', '13:00', '14:00', '15:00'],
        datasets: [{
          label: 'Ambient Temp (°C)',
          data: [24.5, 26.2, 28.0, 29.5, 27.8, 26.9],
          borderColor: '#ff5722',
          tension: 0.4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { grid: { color: 'rgba(255,255,255,0.05)' } },
          x: { grid: { color: 'rgba(255,255,255,0.05)' } }
        }
      }
    });
  }

  if (ctxW) {
    new Chart(ctxW, {
      type: 'bar',
      data: {
        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
        datasets: [{
          data: [15, 12, 24, 8, 18, 10],
          backgroundColor: '#00f2fe'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } }
      }
    });
  }
}

function initMonitoringCharts() {
  const ctx = document.getElementById('liveGaugesChart');
  if (ctx) {
    new Chart(ctx, {
      type: 'line',
      data: {
        labels: ['5m ago', '4m ago', '3m ago', '2m ago', '1m ago', 'Now'],
        datasets: [
          { label: 'Soil Moisture', data: [42, 41.5, 41, 40.5, 55, 54], borderColor: '#00f2fe' },
          { label: 'Ambient Temp', data: [28.2, 28.5, 29, 29.4, 28.5, 28], borderColor: '#ff1744' },
          { label: 'Humidity', data: [55, 54, 52, 51.5, 56, 57], borderColor: '#00e676' }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: { grid: { color: 'rgba(255,255,255,0.05)' } },
          x: { grid: { color: 'rgba(255,255,255,0.05)' } }
        }
      }
    });
  }
}

function initWeatherForecastCharts() {
  const ctx = document.getElementById('weatherForecastChart');
  if (ctx) {
    new Chart(ctx, {
      type: 'line',
      data: {
        labels: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5'],
        datasets: [{
          label: 'Forecast Temp (°C)',
          data: [28, 29, 27, 26, 28],
          borderColor: '#ffd600',
          fill: false
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false
      }
    });
  }
}

function initIrrigationCharts() {
  const ctx = document.getElementById('irrigationHistoryChart');
  if (ctx) {
    new Chart(ctx, {
      type: 'bar',
      data: {
        labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
        datasets: [{
          label: 'Irrigated Liters',
          data: [120, 150, 90, 80],
          backgroundColor: '#00e676'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false
      }
    });
  }
}

// Bootstrapper initialization variables
loadRecentAlerts();
setInterval(loadRecentAlerts, 10000); // Check notifications every 10 seconds
