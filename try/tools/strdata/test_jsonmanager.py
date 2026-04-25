import pytest
from src.tools.strdata.jsonmanager import JsonManager

def test_json_manager_clone():
    """Verify that clone creates a deep copy (independent references)."""
    original = JsonManager({"list": [1, 2]})
    cloned = original.clone()
    
    # Modify original
    original.get("list").append(3)
    
    assert cloned.get("list") == [1, 2], "Clone should not be affected by original changes"
    assert original.get("list") == [1, 2, 3]

def test_json_manager_copy():
    """Verify copy only updates existing keys and ignores new ones from target."""
    actual = JsonManager({"id": 1, "name": "Old"})
    target = JsonManager({"id": 1, "name": "New", "extra": "ignored"})
    
    actual.copy(target)
    
    assert actual.get("name") == "New"
    assert actual.contains("extra") is False, "Copy should not add new keys"

def test_json_manager_merge():
    """Verify merge adds keys and handles None values correctly."""
    actual = JsonManager({"id": None, "name": "Old", "stay": "val"})
    target = JsonManager({"id": 100, "name": None, "new_key": "added"})
    
    actual.merge(target)
    
    assert actual.get("id") == 100, "None in actual should be overwritten"
    assert actual.get("name") == "Old", "None in target should be discarded (preserve actual)"
    assert actual.get("new_key") == "added", "New keys from target should be added"
    assert actual.get("stay") == "val"

def test_json_manager_clean():
    jm = JsonManager({"a": 1})
    jm.clean()
    assert jm.to_json() == {}

def test_json_manager_deep_set():
    jm = JsonManager()
    # Creamos una estructura profunda de la nada
    jm.set("auth/v2/token", "secret_123")
    
    assert jm.get("auth/v2/token") == "secret_123"
    assert isinstance(jm.get("auth"), dict)
    assert jm.get("auth/v2") == {"token": "secret_123"}

def test_json_manager_deep_taph():
    actual = JsonManager({"status_code": 200, "data": {"TTL": 1800, "token": "mytoken"}})
    # ¡Ahora esto funcionará perfectamente!
    assert actual.get("data/token") == "mytoken"

def test_json_manager_extreme_deep_path():
    jm = JsonManager()
    
    # 1. Set profundo con creación de niveles
    jm.set("v1/api/auth/roles/0", "admin")
    assert jm.get("v1/api/auth/roles/0") == "admin"
    
    # 2. Contains profundo
    assert jm.contains("v1/api/auth/roles") is True
    assert jm.contains("v1/api/wrong") is False
    
    # 3. Remove profundo
    jm.remove("v1/api/auth/roles")
    assert jm.contains("v1/api/auth/roles") is False
    assert jm.contains("v1/api/auth") is True # El padre sigue ahí