from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from datetime import datetime, timezone
import math
app=FastAPI(title='LandGuard AI API',version='1.0.0')
app.add_middleware(CORSMiddleware,allow_origins=['*'],allow_credentials=True,allow_methods=['*'],allow_headers=['*'])
alerts=[{'id':1,'title':'Critical slope movement detected','location':'Rangpo Road, Darjeeling','severity':'Critical','time':'8 min ago','message':'Slope movement detected from terrain and field signals.','status':'Active'},{'id':2,'title':'Rainfall threshold exceeded','location':'Kalimpong Block','severity':'High','time':'21 min ago','message':'Rainfall has crossed the warning threshold.','status':'Active'},{'id':3,'title':'Road blockage reported','location':'NH-10, Sevoke','severity':'Moderate','time':'42 min ago','message':'Citizen report indicates partial blockage.','status':'Active'}]
reports=[]
class Prediction(BaseModel): rainfall:float=Field(ge=0,le=300); slope:float=Field(ge=0,le=90); soilMoisture:float=Field(ge=0,le=100); historicalEvents:float=Field(0,ge=0,le=10); satelliteChange:float=Field(0,ge=0,le=100)
class Report(BaseModel): name:str; location:str; type:str; description:str
@app.get('/')
def root(): return {'service':'LandGuard AI','status':'online'}
@app.get('/api/dashboard')
def dashboard(): return {'zones':128,'activeAlerts':7,'avgRisk':61.4,'leadTime':42,'weather':{'temperature':28,'rainfall':68,'humidity':91}}
@app.get('/api/alerts')
def get_alerts(): return alerts
@app.post('/api/prediction')
def prediction(x:Prediction):
    rainfall=min(x.rainfall/100,1)*35; slope=min(x.slope/45,1)*20; soil=x.soilMoisture/100*20; hist=min(x.historicalEvents/5,1)*15; sat=x.satelliteChange/100*10
    score=round(min(100,rainfall+slope+soil+hist+sat))
    level='Critical' if score>=80 else 'High' if score>=60 else 'Moderate' if score>=30 else 'Low'
    return {'score':score,'level':level,'confidence':round(88+min(11,abs(score-50)/5),1),'rainfall':x.rainfall,'slope':x.slope,'soilMoisture':x.soilMoisture,'message':f'{level} landslide probability based on fused rainfall, terrain, soil and historical signals.','updatedAt':datetime.now(timezone.utc).isoformat()}
@app.post('/api/reports')
def create_report(x:Report):
    item=x.model_dump(); item.update({'id':len(reports)+1,'status':'Received','createdAt':datetime.now(timezone.utc).isoformat()}); reports.append(item); return item
@app.get('/api/reports')
def get_reports(): return reports
@app.get('/api/routes')
def routes(): return {'origin':'Darjeeling','destination':'Siliguri','distanceKm':68,'etaMinutes':138,'risk':'Low','blockedSegments':1}
