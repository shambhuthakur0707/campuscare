# CampusCare

## Backend
    cd backend
    cp .env.example .env             # set SUPERVISOR_API_KEY
    python3 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python -m pytest -q
    uvicorn main:app --reload

## Portals (Node 20+, one terminal each)
    cd frontend/student-portal       # :3000
    cd frontend/technician-desk      # :3001
    cd frontend/supervisor-center    # :3002
    npm install && npm run dev

## Docker
    SUPERVISOR_API_KEY=choose-a-key docker compose up --build

Agents are rule-based stubs, storage is in memory, and only supervisor actions need a key.
