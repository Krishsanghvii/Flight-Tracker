from fastapi import APIRouter
import pandas as pd
import os

router = APIRouter()

# Load airports data on startup (simple caching)
AIRPORTS_FILE = "backend_python/data/airports.csv"
airports_df = None

def load_airports():
    global airports_df
    if os.path.exists(AIRPORTS_FILE):
        airports_df = pd.read_csv(AIRPORTS_FILE)
        # Keep only relevant columns and filter for major airports to save memory
        airports_df = airports_df[['id', 'ident', 'type', 'name', 'latitude_deg', 'longitude_deg', 'iso_country', 'municipality', 'iata_code']]
        airports_df = airports_df[airports_df['type'].isin(['large_airport', 'medium_airport'])]
        airports_df = airports_df.fillna("")

@router.on_event("startup")
async def startup_event():
    load_airports()

@router.get("/")
def get_airports(country: str = None):
    if airports_df is None:
        return {"error": "Data not loaded"}
    
    df = airports_df
    if country:
        df = df[df['iso_country'] == country]
    
    # Return top 100 to avoid huge payloads
    return df.head(100).to_dict(orient="records")

@router.get("/search")
def search_airports(q: str):
    if airports_df is None:
        return {"error": "Data not loaded"}
    
    query = q.lower()
    mask = (
        airports_df['name'].str.lower().str.contains(query) | 
        airports_df['iata_code'].str.lower().str.contains(query) |
        airports_df['municipality'].str.lower().str.contains(query)
    )
    results = airports_df[mask].head(20)
    return results.to_dict(orient="records")
