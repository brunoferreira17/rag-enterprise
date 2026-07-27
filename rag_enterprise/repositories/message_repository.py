from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rag_enterprise.database.enums.message_role import MessageRole
from rag_enterprise.database.models.message import Message


class MessageRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, conversation_id: UUID, role: MessageRole, content: str) -> Message:
        message = Message(conversation_id=conversation_id, role=role, content=content)

        self.session.add(message)

        try:
            await self.session.commit()
            await self.session.refresh(message)
            return message

        except Exception:
            await self.session.rollback()
            raise

    async def list_by_conversation(
        self,
        conversation_id: UUID,
    ) -> list[Message]:
        statement = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.asc())
        )

        result = await self.session.execute(statement)

        return list(result.scalars().all())

    async def delete(
        self,
        message: Message,
    ) -> None:
        await self.session.delete(message)

        try:
            await self.session.commit()

        except Exception:
            await self.session.rollback()
            raise
