from rag_enterprise.core.config import settings


def test_settings_are_loaded():
    """
    Verifica que o ficheiro .env foi carregado
    e que as configurações obrigatórias existem.
    """

    assert settings.db_user
    assert settings.db_password
    assert settings.db_name
    assert settings.db_host
    assert settings.db_port


def test_database_url_is_generated():
    """
    Verifica que a DATABASE URL é criada corretamente
    pelo campo calculado do Settings.
    """

    assert settings.database_url.startswith("postgresql+asyncpg://")


def test_database_url_contains_database_name():
    """
    Confirma que a URL contém a base de dados configurada.
    """

    assert settings.db_name in settings.database_url
