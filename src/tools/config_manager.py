# src/tools/config_manager.py

import os
from src.tools.strdata.jsonmanager import JsonManager


class ConfigManager:
    _settings = None
    REQUIRED_VARS = ["host", "user", "password", "timeout", "gateway"]

    @classmethod
    def load_config(cls, env_name: str):
        """Load configuration from JSON file based on environment name."""
        config_dir = os.path.join(os.path.dirname(__file__), "..", "..", "config")
        config_file = os.path.join(config_dir, f"{env_name}.json")

        if not os.path.exists(config_file):
            raise FileNotFoundError(f"Configuration file not found: {config_file}")

        settings = JsonManager()
        settings.load(config_file)

        cls._validate(settings, env_name)
        cls._settings = settings

    @classmethod
    def _validate(cls, settings: JsonManager, env_name: str):
        """Validate required variables."""
        for var in cls.REQUIRED_VARS:
            if not settings.contains(var):
                raise AttributeError(
                    f"Configuration Error: Missing variable '{var}' in {env_name}.json"
                )

        if settings.get("gateway") is True:
            if not settings.contains("proxy_host") or not settings.get("proxy_host"):
                raise AttributeError(
                    f"Configuration Error: 'gateway' is True but 'proxy_host' "
                    f"is missing or empty in {env_name}.json"
                )

    @classmethod
    def get(cls):
        """Returns the current settings."""
        if cls._settings is None:
            raise RuntimeError("ConfigManager has not been initialized.")
        return cls._settings

    @classmethod
    def reset(cls):
        """Reset settings (useful for testing)."""
        cls._settings = None


settings = ConfigManager
