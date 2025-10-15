"""IP location service using ipapi.co API"""

import httpx
from typing import Optional


async def get_location(ip: Optional[str]) -> dict:
    """
    Get location information for an IP address.
    
    Args:
        ip: The IP address to look up. If None, returns unknown values.
    
    Returns:
        Dict containing IP address and country name.
        Taiwan is returned as "taiwan" (lowercase).
    """
    if not ip:
        return {"ip": "unknown", "country": "unknown"}
    
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"https://ipapi.co/{ip}/json/")
            response.raise_for_status()
            
            data = response.json()
            
            # Get country name from the response
            country_name = data.get("country_name", "unknown")
            
            # Handle Taiwan specifically - convert to lowercase
            if country_name and country_name.lower() == "taiwan":
                country_name = "taiwan"
            
            return {
                "ip": ip,
                "country": country_name if country_name else "unknown"
            }
            
    except (httpx.HTTPError, httpx.TimeoutException, KeyError, ValueError):
        # Return unknown for any network errors or invalid responses
        return {"ip": ip, "country": "unknown"}