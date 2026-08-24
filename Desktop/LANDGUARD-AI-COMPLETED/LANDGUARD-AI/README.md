# LANDGUARD AI

Multimodal AI-powered landslide prediction and emergency intelligence prototype for SIH.

## Quick start

### Backend
```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Demo login is prefilled.

The prototype includes Dashboard, Risk Map, Alerts, Citizen Reports, Analytics and Safe Routes. The backend provides dashboard, alert, prediction, report and route APIs. The remaining domain folders are retained for the full SIH architecture and can be connected to production data/models later.
