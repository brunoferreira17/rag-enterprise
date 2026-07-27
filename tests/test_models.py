import pytest
from sqlalchemy import select

from rag_enterprise.database.enums.message_role import MessageRole
from rag_enterprise.database.models.conversation import Conversation
from rag_enterprise.database.models.message import Message


@pytest.mark.asyncio
async def test_create_conversation_with_message(db_session):
    """
    Testa criação de Conversation e Message
    e a relação entre ambas.
    """

    conversation = Conversation(
        title="Teste RAG",
    )

    db_session.add(conversation)

    await db_session.commit()

    await db_session.refresh(conversation)

    assert conversation.id is not None

    message = Message(
        conversation_id=conversation.id,
        role=MessageRole.USER,
        content="Olá mundo",
    )

    db_session.add(message)

    await db_session.commit()

    await db_session.refresh(message)

    assert message.id is not None
    assert message.conversation_id == conversation.id


@pytest.mark.asyncio
async def test_conversation_loads_messages(db_session):
    """
    Confirma que a relationship:

    Conversation -> Messages

    funciona corretamente.
    """

    conversation = Conversation(
        title="Conversation relationship test",
    )

    message = Message(
        role=MessageRole.USER,
        content="Mensagem teste",
    )

    conversation.messages.append(message)

    db_session.add(conversation)

    await db_session.commit()

    await db_session.refresh(conversation)

    await db_session.refresh(conversation, ["messages"])

    assert len(conversation.messages) == 1

    assert conversation.messages[0].content == "Mensagem teste"


@pytest.mark.asyncio
async def test_delete_conversation_cascades_messages(db_session):
    """
    Confirma que ao apagar uma Conversation
    as Messages associadas são removidas.
    """

    conversation = Conversation(
        title="Cascade test",
    )

    message = Message(
        role=MessageRole.USER,
        content="Mensagem temporária",
    )

    conversation.messages.append(message)

    db_session.add(conversation)

    await db_session.commit()

    conversation_id = conversation.id

    await db_session.delete(conversation)

    await db_session.commit()

    result = await db_session.execute(
        select(Message).where(Message.conversation_id == conversation_id)
    )

    remaining_message = result.scalar_one_or_none()

    assert remaining_message is None
