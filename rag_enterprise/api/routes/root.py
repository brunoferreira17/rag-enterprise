from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def getInfo():
    return {
  "name": "RAG Enterprise",
  "version": "0.1.0",
  "status": "running"
}