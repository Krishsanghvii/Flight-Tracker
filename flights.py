from fastapi import APIRouter, Query
from services import opensky_service
from typing import Optional, List

router = APIRouter()

@router.get("/")
def get_flights(
    min_lat: Optional[float] = None,
    min_lon: Optional[float] = None,
    max_lat: Optional[float] = None,
    max_lon: Optional[float] = None
):
    bbox = None
    if all(v is not None for v in [min_lat, min_lon, max_lat, max_lon]):
        bbox = (min_lat, min_lon, max_lat, max_lon)
    
    flights = opensky_service.get_live_flights(bbox)
    return {"count": len(flights), "data": flights}

@router.get("/stats")
def get_stats():
    flights = opensky_service.get_live_flights()
    
    airline_stats = {}
    origin_stats = {}
    
    for f in flights:
        # Count origins as a proxy for routes/airlines since OpenSky doesn't give airline names directly
        country = f.get('origin_country', 'Unknown')
        origin_stats[country] = origin_stats.get(country, 0) + 1
        
    # Mocking airline stats for now as OpenSky only gives ICAO24/Callsign
    # We could infer airline from callsign (e.g. BAW -> British Airways) but let's keep it simple
    return {
        "airlines": {"Global": len(flights)}, # Placeholder
        "routes": origin_stats
    }
