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

## Notes

- The service uses `ipapi.co` for IP geolocation
- When behind a proxy, the service gets the IP from `request.client.host`
- For production deployment behind a reverse proxy, you may need to handle `X-Forwarded-For` headers