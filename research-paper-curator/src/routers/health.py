from fastapi import APIRouter
from sqlalchemy import text

from src.db.database import engine
from src.services.opensearch.client import make_opensearch_client

router = APIRouter()

def check_database() -> str:
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            if result.scalar() == 1:
                return "Database connection is healthy."
            else:
                return "Database connection failed."
    except Exception as e:
        return f"Database connection error: {type(e).__name__}: {str(e)}"

def check_opensearch() -> str:
    try:
        client = make_opensearch_client()
        response = client.ping()
        if response:
            return "OpenSearch connection is healthy."
        else:
            return "OpenSearch connection failed."
    except Exception as e:
        return f"OpenSearch connection error: {type(e).__name__}: {str(e)}"


@router.get("/health")
def health_check() -> dict:
    """Endpoint to check the health of the database and OpenSearch connections."""
    db_status = check_database()
    os_status = check_opensearch()
    print(f"Health Check - Database: {db_status}, OpenSearch: {os_status}")
    return {
        "database": db_status,
        "opensearch": os_status,
    }