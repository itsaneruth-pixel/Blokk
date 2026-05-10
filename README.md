# Blokk – AI-Powered Productivity OS

Blokk is an AI-powered productivity operating system that automatically converts a chaotic list of tasks into an optimized daily schedule with deep-focus blocks and strategic recovery periods.

## Features

- **Intelligent Execution Assistant**: Transforms a JSON task list into a sequenced, time-blocked calendar.
- **AI Scheduling Engine**:
  - **Prioritization**: Sequences tasks based on priority levels and approaching deadlines.
  - **Burnout Prevention**: Automatically inserts a 15-minute "Recovery Block" after every 120 minutes of work.
- **Productivity Analytics**: Calculates real-time metrics like Completion Rate, Focus Hours, and a weighted Productivity Score.
- **Smart Dashboard**: A clean React + Tailwind v4 UI for task management and a dynamic timeline view.

## Technical Stack

- **Backend**: Python, FastAPI, SQLModel, Pydantic v2, SQLite.
- **Frontend**: React 18, Vite, Tailwind CSS v4, Lucide Icons.
- **Testing**: Python Unittest & Playwright E2E.

## Getting Started

### Backend Setup

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```

## Testing

### Backend Tests
Run the following command from the root directory:
```bash
export PYTHONPATH=$PYTHONPATH:. && pytest tests/test_scheduler.py tests/test_api.py
```

### E2E Tests
1. Ensure both backend and frontend servers are running.
2. From the `frontend` directory, run:
   ```bash
   npx playwright test ../tests/e2e/schedule.spec.js
   ```

## Development

- **Pydantic v2**: Follows the latest data validation practices.
- **Tailwind v4**: Utilizes the modern CSS framework for high-performance UI components.
