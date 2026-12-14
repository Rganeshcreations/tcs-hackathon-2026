# Commerce Operations Web UI — Part 1

This is the customer-facing operations portal foundation for the project. It is intentionally presented as a conventional commerce operations product rather than an AI-branded demo.

## Stack
- React 18
- Vite
- Recharts
- Lucide icons

## Run locally
From this directory:

```bash
npm install
npm run dev
```

Open http://127.0.0.1:5173.

## Part 1 scope
- Responsive application shell, store switcher, navigation and profile area.
- Operations overview with performance cards, trend chart, journey progression and recent issues.
- Friction queue with search, priority filter and local resolve interaction.
- Structured placeholders for customer directory, orders, payments, reports and settings.
- Clearly labelled illustrative demo figures.

## Data boundary
All figures and customer records in this phase are static demo data. The resolve action changes only browser state. No API or MySQL records are read or modified in Part 1. Backend integration is reserved for Part 2.
