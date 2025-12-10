from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import flights, airports

app = FastAPI(title="Flight Price & Route Explorer API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(flights.router, prefix="/api/flights", tags=["flights"])
app.include_router(airports.router, prefix="/api/airports", tags=["airports"])

@app.get("/")
def read_root():
    return {"message": "Flight Price & Route Explorer API is running"}
