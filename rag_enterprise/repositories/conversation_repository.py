from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rag_enterprise.database.models.conversation import Conversation


class ConversationRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, title: str = "New Chat") -> Conversation:
        conversation = Conversation(title=title)

        self.session.add(conversation)

        try:
            await self.session.commit()
            await self.session.refresh(conversation)
            return conversation

        except Exception:
            await self.session.rollback()
            raise

    async def get_by_id(self, conversation_id: UUID) -> Conversation | None:
        statement = select(Conversation).where(Conversation.id == conversation_id)

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def list(self) -> list[Conversation]:
        statement = select(Conversation).order_by(Conversation.created_at.desc())

        result = await self.session.execute(statement)

        return list(result.scalars().all())

    async def delete(self, conversation: Conversation) -> None:
        await self.session.delete(conversation)

        try:
            await self.session.commit()

        except Exception:
            await self.session.rollback()
            raise
