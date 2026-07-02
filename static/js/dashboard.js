async function loadSensors() {
  try {
    const r = await fetch('/api/sensors/latest');
    if (!r.ok) return;
    const data = await r.json();
    const el = document.getElementById('sensor-list');
    el.innerHTML = data.map(s =>
      `<div class="sensor-row"><span>${s.name}</span><span>${s.value} ${s.unit || ''}</span></div>`
    ).join('') || '<p>No data yet.</p>';
  } catch (e) {
    console.error(e);
  }
}

async function loadContainers() {
  try {
    const r = await fetch('/api/containers');
    if (!r.ok) return;
    const data = await r.json();
    const el = document.getElementById('container-list');
    el.innerHTML = data.map(c =>
      `<div class="container-row"><span>${c.name}</span><span>${c.status}</span></div>`
    ).join('') || '<p>No containers tracked.</p>';
  } catch (e) {
    console.error(e);
  }
}

loadSensors();
loadContainers();
setInterval(loadSensors, 15000);
setInterval(loadContainers, 30000);
