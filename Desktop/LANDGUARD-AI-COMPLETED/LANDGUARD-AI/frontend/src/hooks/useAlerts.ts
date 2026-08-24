import {useEffect,useState} from 'react'; import {getAlerts} from '../services/api'; import {Alert} from '../types/risk';
export function useAlerts(){const [alerts,setAlerts]=useState<Alert[]>([]); useEffect(()=>{getAlerts().then(setAlerts).catch(()=>setAlerts([]))},[]); return {alerts,setAlerts};}
