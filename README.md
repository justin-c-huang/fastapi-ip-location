# FastAPI IP Location Service

A simple FastAPI service that returns the caller's IP address and country location.

## Features

- Get caller's IP address and country information
- Returns Taiwan as "taiwan" (lowercase)
- Built with FastAPI and managed with uv

## Installation

This project uses `uv` for dependency management. Make sure you have `uv` installed.

```bash
# Install dependencies
uv sync --dev
```

## Running the Application

```bash
# Start the development server
uv run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### GET /location

Returns the caller's IP address and country.

**Response:**
```json
{
  "ip": "192.168.1.1",
  "country": "taiwan"
}
```

## Testing

```bash
# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=app

# Run tests verbosely
uv run pytest -v
```

## Project Structure

```
fastapi-ip-location/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   └── services/
│       ├── __init__.py
│       └── ip_location.py   # IP location service
├── tests/
│   ├── __init__.py
│   └── test_main.py     # Test cases
├── pyproject.toml       # Project configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Development

1. Make changes to the code
2. Run tests to ensure everything works
3. Use `uv run uvicorn app.main:app --reload` for development with auto-reload

## Deployment

### Railway (Recommended)

1. Create account at [railway.app](https://railway.app)
2. Install Railway CLI: `npm install -g @railway/cli`
3. Login: `railway login`
4. Deploy: `railway up`

### Render

1. Create account at [render.com](https://render.com)
2. Connect your GitHub repository
3. Create new Web Service
4. Build Command: `uv sync`
5. Start Command: `uv run uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Fly.io

1. Install flyctl: `curl -L https://fly.io/install.sh | sh`
2. Login: `fly auth login`
3. Create app: `fly launch`

## Notes

- The service uses `ipapi.co` for IP geolocation
- Production deployment automatically detects real client IP through proxy headers
- Supports X-Forwarded-For, X-Real-IP, and CF-Connecting-IP headers
- Taiwan is always returned as "taiwan" (lowercase)
