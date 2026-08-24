export function connectAlerts(onMessage:(data:any)=>void){let timer=window.setInterval(()=>onMessage({type:'heartbeat',at:new Date().toISOString()}),10000); return ()=>window.clearInterval(timer)}
