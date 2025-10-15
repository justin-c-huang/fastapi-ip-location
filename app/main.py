"""FastAPI application for IP location service"""

from fastapi import FastAPI, Request
from app.services.ip_location import get_location

app = FastAPI(
    title="IP Location Service",
    description="A service that returns the caller's IP address and country location",
    version="0.1.0"
)


@app.get("/location")
async def get_caller_location(request: Request) -> dict:
    """
    Get the caller's IP address and country location.
    
    Returns:
        Dict containing the caller's IP address and country.
        Taiwan is returned as "taiwan" (lowercase).
    """
    # Get the client IP address from the request
    client_ip = None
    if request.client:
        client_ip = request.client.host
    
    # Get location information
    location_info = await get_location(client_ip)
    
    return location_info


@app.get("/")
async def root():
    """Root endpoint with basic information"""
    return {
        "message": "IP Location Service",
        "version": "0.1.0",
        "endpoint": "/location"
    }