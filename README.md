<<<<<<< HEAD
# Skylark-Drones-BI-Agent
=======
# Skylark BI Agent

This project provides a simple business intelligence assistant with:
- a FastAPI backend in backend/
- a React + Vite frontend in frontend/
- Gemini AI integration via backend/ai_agent.py

## Setup

1. Create a Python virtual environment and install backend dependencies:
   - python -m venv venv
   - .\venv\Scripts\activate
   - pip install -r backend/requirements.txt

2. Copy .env.example to .env and fill in your keys.

3. Start the backend:
   - uvicorn backend.main:app --reload

4. Start the frontend:
   - cd frontend
   - npm install
   - npm run dev
>>>>>>> 493a34a (initial commit)
