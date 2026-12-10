from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db import get_db
from app.errors import register_error_handlers
from app.routers import auth

app = FastAPI(title="Event Ticket Booking API")
register_error_handlers(app)
app.include_router(auth.router)


@app.get("/api/health")
def health_check(db: Session = Depends(get_db)) -> JSONResponse:
    """Report whether the API is up and can reach its database."""
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return JSONResponse(
            status_code=503, content={"status": "error", "database": "unreachable"}
        )
    return JSONResponse(content={"status": "ok", "database": "ok"})
