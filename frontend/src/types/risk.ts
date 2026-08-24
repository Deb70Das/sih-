export type RiskLevel='Low'|'Moderate'|'High'|'Critical';
export interface RiskPrediction{score:number;level:RiskLevel;confidence:number;rainfall:number;slope:number;soilMoisture:number;message:string;updatedAt:string}
export interface Alert{ id:number; title:string; location:string; severity:RiskLevel; time:string; message:string; status:'Active'|'Resolved' }
