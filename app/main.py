from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Conversational Assessment Recommender",
    version="0.1.0",
    description="A catalog-grounded SHL assessment recommendation API.",
)

app.include_router(router)

