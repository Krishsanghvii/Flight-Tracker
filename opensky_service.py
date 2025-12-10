import requests
import logging

logger = logging.getLogger(__name__)

OPENSKY_URL = "https://opensky-network.org/api/states/all"

def get_live_flights(bbox=None):
    """
    Fetch live flight states from OpenSky Network.
    bbox: tuple (min_lat, min_lon, max_lat, max_lon) for filtering.
    """
    params = {}
    if bbox:
        params = {
            "lamin": bbox[0],
            "lomin": bbox[1],
            "lamax": bbox[2],
            "lomax": bbox[3]
        }
    
    try:
        response = requests.get(OPENSKY_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # OpenSky returns a list of lists. We map it to a dictionary for easier consumption.
        # columns: icao24, callsign, origin_country, time_position, last_contact, longitude, latitude, baro_altitude, on_ground, velocity, true_track, vertical_rate, sensors, geo_altitude, squawk, spi, position_source
        
        flights = []
        if data['states']:
            for state in data['states']:
                # Filter out flights with no position
                if state[5] is None or state[6] is None:
                    continue
                    
                flights.append({
                    "icao24": state[0],
                    "callsign": state[1].strip(),
                    "origin_country": state[2],
                    "longitude": state[5],
                    "latitude": state[6],
                    "altitude": state[7],
                    "velocity": state[9],
                    "true_track": state[10],
                    "on_ground": state[8]
                })
        return flights
    except Exception as e:
        logger.error(f"Error fetching OpenSky data: {e}")
        return []
