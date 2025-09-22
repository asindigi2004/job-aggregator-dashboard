from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Job Aggregator API")

# Include all routes
app.include_router(router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "Job Aggregator API is running!"}
