"""Tests for FastAPI IP location service"""

import pytest
import pytest_httpx
import re
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_root_endpoint():
    """Test the root endpoint returns basic information"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "IP Location Service"
    assert data["version"] == "0.1.0"
    assert data["endpoint"] == "/location"


@pytest.mark.asyncio
async def test_location_endpoint_with_taiwan(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint returns 'taiwan' for Taiwan"""
    # Mock any IP API call to return Taiwan - use pattern matching for any IP
    httpx_mock.add_response(
        method="GET",
        url=re.compile(r"https://ipapi\.co/[^/]+/json/"),
        json={
            "ip": "192.168.1.1",
            "country_name": "Taiwan",
            "country_code": "TW"
        }
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert "ip" in data
    assert data["country"] == "taiwan"  # Should be lowercase


@pytest.mark.asyncio
async def test_location_endpoint_with_other_country(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint with non-Taiwan country"""
    # Mock the external API response for US
    httpx_mock.add_response(
        method="GET",
        url=re.compile(r"https://ipapi\.co/[^/]+/json/"),
        json={
            "ip": "8.8.8.8",
            "country_name": "United States",
            "country_code": "US"
        }
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert "ip" in data
    assert data["country"] == "United States"  # Should remain as-is


@pytest.mark.asyncio 
async def test_location_endpoint_with_taiwan_case_insensitive(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint handles Taiwan in different cases"""
    # Mock the external API response with "TAIWAN" (uppercase)
    httpx_mock.add_response(
        method="GET",
        url=re.compile(r"https://ipapi\.co/[^/]+/json/"),
        json={
            "ip": "1.1.1.1",
            "country_name": "TAIWAN",
            "country_code": "TW"
        }
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert data["country"] == "taiwan"  # Should be lowercase


@pytest.mark.asyncio
async def test_location_endpoint_api_error(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint when external API fails"""
    # Mock API error response
    httpx_mock.add_response(
        method="GET",
        url=re.compile(r"https://ipapi\.co/[^/]+/json/"),
        status_code=500
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert "ip" in data
    assert data["country"] == "unknown"  # Should return unknown on API failure


@pytest.mark.asyncio
async def test_location_endpoint_timeout(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint handles timeout gracefully"""
    import httpx
    
    # Mock timeout exception for any IP API call
    httpx_mock.add_exception(
        httpx.TimeoutException("Request timeout"),
        url=re.compile(r"https://ipapi\.co/[^/]+/json/")
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert data["country"] == "unknown"  # Should return unknown on timeout


@pytest.mark.asyncio
async def test_location_endpoint_invalid_json(httpx_mock: pytest_httpx.HTTPXMock):
    """Test location endpoint handles invalid JSON response"""
    # Mock invalid JSON response
    httpx_mock.add_response(
        method="GET",
        url=re.compile(r"https://ipapi\.co/[^/]+/json/"),
        text="invalid json response"
    )
    
    # Make request to our API
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    assert data["country"] == "unknown"  # Should return unknown on invalid JSON


def test_location_response_format():
    """Test that location endpoint always returns expected JSON format"""
    response = client.get("/location")
    
    assert response.status_code == 200
    data = response.json()
    
    # Check required fields exist
    assert "ip" in data
    assert "country" in data
    
    # Check data types
    assert isinstance(data["ip"], str)
    assert isinstance(data["country"], str)