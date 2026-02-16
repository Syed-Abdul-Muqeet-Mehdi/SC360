# Smart Campus 360

Smart Campus 360 is a centralized, web-based campus management system for **Admin, Teacher, and Student** stakeholders. This v2 iteration improves production readiness with stronger backend validation, stricter data integrity constraints, expanded API coverage, and a richer frontend connected to live API stats.

## Tech Stack
- **Frontend:** React + TypeScript + Vite
- **Backend:** Django + Django REST Framework
- **Database:** PostgreSQL (default), SQLite fallback for local tests
- **Deployment:** Docker + docker-compose
- **CI:** GitHub Actions

## Core v2 Features

### Backend
- Custom role-based `User` model (`admin`, `teacher`, `student`)
- Academic models: `Course`, `Enrollment`, `Attendance`
- Communication models: `Announcement`, `Message`
- Finance models: `FeeRecord`, `Scholarship`
- New endpoint: `GET /api/me/` for authenticated profile
- Dashboard analytics endpoint: `GET /api/dashboard/`
- Serializer-level validation improvements (enrollment role checks, teacher role checks, anti-self messaging)
- Data integrity constraints:
  - unique attendance per enrollment/date
  - unique fee record per student/month
- Security and API defaults:
  - token auth
  - pagination defaults
  - secure cookie flags based on environment

### Frontend
- Improved modular UI and status table for system components
- Live API login form + dashboard metrics pull
- Reusable `StatCard` component
- Better responsive styling and usability states
- Dark mode/light mode support

## API Overview
- `POST /api/login/`
- `GET /api/me/`
- `GET /api/dashboard/`
- REST resources:
  - `/api/users/`
  - `/api/courses/`
  - `/api/enrollments/`
  - `/api/attendance/`
  - `/api/announcements/`
  - `/api/messages/`
  - `/api/fees/`
  - `/api/scholarships/`

## Run with Docker
```bash
docker compose up --build
```

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`

## Local Development

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export USE_SQLITE=true
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Testing
```bash
python -m compileall backend
python backend/manage.py test campus --settings=config.settings
```

> If dependency install is restricted in your environment (proxy/registry policy), run the same commands in CI or a network-enabled environment.

## Scope Notes
### Optional units (planned)
- Online classes
- Online meetings
- Online tests/papers

### Explicit exclusions
- Native mobile apps (Android/iOS)
- Online banking/payment gateway integration
- Offline synchronization mode
