from fastapi import FastAPI

from rag_enterprise.api.router import api_router

app = FastAPI(
    title="RAG Enterprise",
    version="0.1.0",
    description="Enterprise-grade RAG system built for learning AI and Software Engineering.",
)

app.include_router(api_router)
