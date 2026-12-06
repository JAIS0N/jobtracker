# JobTracker

JobTracker is a Chrome extension and web dashboard that helps you keep your job search organized. Save a posting in one click, track its progress, and review your search from a single place.

The extension detects job listings on LinkedIn, Indeed, Glassdoor, Greenhouse, Lever, Handshake, Workday, and SimplyHired. It can collect details such as the company, role, location, salary, and job description.

![Tests](https://img.shields.io/badge/tests-24%20passing-brightgreen)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-blue)
![Python](https://img.shields.io/badge/python-3.13-3776AB)
![React](https://img.shields.io/badge/react-18-61DAFB)

---

## See It in Action

The screenshots use fictional demo applications.

### Floating badge

On a supported job posting, the extension identifies available job details. Save the listing as **Wishlist** or **Applied** with one click.

![Floating Badge](docs/screenshots/badge.png)

### Extension popup

Review saved applications, filter by status, or add an entry without leaving the page.

![Extension Popup](docs/screenshots/popup.png)

### Kanban dashboard

Move applications through six stages: Wishlist, Applied, OA, Interview, Offer, and Rejected. Sort columns by date or name, and open the original posting from a card.

![Kanban Dashboard](docs/screenshots/kanban.png)

### Analytics

See your application funnel, response rate, and the sources of your saved listings.

![Analytics Dashboard](docs/screenshots/analytics.png)

## Architecture

![JobTracker Architecture](docs/screenshots/architecture.png)

## Features

### Job listing detection

Content scripts support eight job platforms and extract listing details with JSON-LD and page parsing. A floating badge lets you save a posting as Wishlist or Applied.

### Duplicate detection

JobTracker checks both the listing URL and normalized company and role names. This helps catch repeat listings on one site as well as the same role posted across sites.

<<<<<<< HEAD
### Authentication & Security
JWT-based auth with 7-day token expiry and bcrypt password hashing. Email normalization prevents duplicate accounts. Generic error messages on login prevent user enumeration. All application data is scoped per user to prevent unauthorized access.
=======
### Application tracking
>>>>>>> 9bcb347 (Rephrase JobTracker README)

Use a drag-and-drop board with six stages: Wishlist, Applied, OA, Interview, Offer, and Rejected. Sort cards by newest, oldest, or name, and open the source listing directly.

### Search analytics

A funnel chart shows progress between stages, while a source chart shows which platforms your listings came from. Summary cards report total applications, response rate, and offers.

### Accounts and data protection

Accounts use JWT authentication and bcrypt password hashing. Email addresses are normalized to avoid duplicate accounts with different capitalization. Application data is scoped to each user, and login errors use generic messages.

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | React 18, TypeScript | Shared, typed UI for the popup and dashboard |
| Extension | Chrome Manifest V3 | Browser extension and service worker platform |
| Build | Vite, CRXJS | Frontend and extension builds |
| Styling | Tailwind CSS | Utility-based styling |
| Drag and drop | @hello-pangea/dnd | Kanban board interactions |
| Charts | Recharts | Dashboard visualizations |
| Backend | FastAPI (Python) | API and interactive documentation |
| ORM | SQLAlchemy | SQLite development and PostgreSQL production support |
| Authentication | python-jose, bcrypt | Token handling and password hashing |
| Parsing | BeautifulSoup4 | Server-side HTML parsing fallback |
| Tests | pytest | Backend tests for auth, CRUD, analytics, and parsers |
| CI/CD | GitHub Actions | Automated tests and Docker builds |
| Containers | Docker | Reproducible deployment |

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Node.js 18 or newer
- Google Chrome

### 1. Start the backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload
```

The API runs at [http://localhost:8000](http://localhost:8000). Interactive API documentation is at [http://localhost:8000/docs](http://localhost:8000/docs).

### 2. Build the extension

```bash
cd extension
npm install
npx vite build
```

### 3. Load the extension in Chrome

1. Open `chrome://extensions`.
2. Turn on **Developer mode**.
3. Select **Load unpacked** and choose the `extension/dist` folder.
4. Find the JobTracker **H** icon in the extensions bar. Use the puzzle-piece menu to pin it if you want it to stay visible.

### 4. Create an account

1. Select the **H** icon and open **Sign Up**.
2. Enter your email, password, and name. Keep your login details for future sessions.
3. You’ll be signed in after registration. Sessions last seven days; sign in again when a session expires.

Open a supported job posting to see the JobTracker badge. Choose **Wishlist** or **Applied** to save it, then use the dashboard to move it through the application stages.

### 5. Run the tests

```bash
cd backend
source venv/bin/activate
pytest tests/ -v
```

### 6. Run with Docker (optional)

```bash
docker compose up --build
```

## API Endpoints

Application and analytics routes require a JWT in the `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Create an account |
| POST | `/api/auth/login` | Sign in and receive a JWT |
| GET | `/api/auth/me` | Get the current user |
| POST | `/api/applications` | Save an application |
| GET | `/api/applications` | List applications; filter by status, search, or tag |
| GET | `/api/applications/:id` | Get one application |
| PUT | `/api/applications/:id` | Update an application |
| PATCH | `/api/applications/:id/status` | Change an application’s status |
| DELETE | `/api/applications/:id` | Delete an application |
| GET | `/api/analytics/summary` | Get totals, response rate, and breakdowns |
| GET | `/api/analytics/funnel` | Count applications by stage |
| POST | `/api/parser/extract-html` | Extract job details from HTML |

## Project Structure

```text
jobtracker/
├── backend/
│   ├── app/                 # API routes, models, auth, database, and parsers
│   ├── tests/               # Application and parser tests
│   ├── Dockerfile
│   └── requirements.txt
├── extension/
│   ├── src/                 # Popup, dashboard, components, and API client
│   ├── manifest.json
│   └── vite.config.ts
├── .github/workflows/ci.yml
├── docker-compose.yml
└── .env.example
```

