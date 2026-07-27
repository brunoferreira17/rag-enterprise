from uuid import UUID

from pydantic import BaseModel


class QuestionRequest(BaseModel):
    conversation_id: UUID | None = None
    question: str
