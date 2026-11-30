
from fastapi import FastAPI

from backend.app.api.routes import health, predictions, batch


app = FastAPI(
    title="Housing Regression API",
    description="API for XGBoost-based house price prediction.",
    version="1.0.0"
)


# Register API routes
app.include_router(health.router)
app.include_router(predictions.router)
app.include_router(batch.router)


@app.get("/")
def root():

    return {
        "message": "Housing Regression API is running"
    }
