# TATA Stores — Commerce Operations Portal

React/Vite frontend for the TATA Stores commerce operations application.

## Run locally

Start the FastAPI and MySQL backend from the repository root:

```powershell
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

Then, in this directory:

```powershell
npm install
npm run dev
```

Open http://127.0.0.1:5173.

## API configuration

Copy `.env.example` to `.env.local` if the API is not at the default local address, then set `VITE_API_BASE_URL`. Vite environment variables are public browser configuration; never put database passwords or private tokens in them.

## Connected functionality

- Live dashboard metrics and journey progression.
- Persisted friction queue with search and priority filters.
- Case workflow status updates persisted through FastAPI to MySQL.
- Customer directory, recorded purchase events and payment events.
- Import CSV event data or load the labelled synthetic sample.
- CSV export of the currently loaded case list.
- Loading, API error, empty-data and retry states.

All customer identifiers in the current schema are external/pseudonymous IDs. This application is still a local hackathon build; authentication and role controls are required before public deployment.
