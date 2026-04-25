import pytest
from src.tools.config_manager import settings


def test_verify_environment_loading():
    current_config = settings.get()

    print(f"\n[INFO] Host: {current_config.get('host')}")
    print(f"[INFO] Usuario: {current_config.get('user')}")

    assert current_config.get("host", "").startswith("http"), (
        "El Host debe ser una URL válida"
    )
    assert current_config.get("user", "") != "", "El Usuario no debe estar vacío"
    assert current_config.get("password", "") != "", "El Password no debe estar vacío"
