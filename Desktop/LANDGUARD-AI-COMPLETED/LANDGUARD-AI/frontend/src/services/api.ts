const BASE=import.meta.env.VITE_API_URL||'http://localhost:8000/api';
export async function getDashboard(){const r=await fetch(`${BASE}/dashboard`); if(!r.ok) throw new Error('API unavailable'); return r.json();}
export async function predictRisk(payload:any){const r=await fetch(`${BASE}/prediction`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)}); if(!r.ok) throw new Error('Prediction failed'); return r.json();}
export async function getAlerts(){const r=await fetch(`${BASE}/alerts`); if(!r.ok) throw new Error('Alerts unavailable'); return r.json();}
export async function createReport(payload:any){const r=await fetch(`${BASE}/reports`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)}); if(!r.ok) throw new Error('Report failed'); return r.json();}
