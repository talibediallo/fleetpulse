from fastapi import Depends, FastAPI
from sqlmodel import Session, text

from app.core.database import get_session
from app.routers import vehicle    

app = FastAPI(
    title="FleetPulse",
    description="Fleet management API",
    version="0.1.0",
)

app.include_router(vehicle.router) 


@app.get("/health")
def health_check(session: Session = Depends(get_session)) -> dict[str, str]:
    search_path = session.exec(text("SHOW search_path")).scalar_one()
    return {"status": "ok", "database": "connected", "search_path": search_path}