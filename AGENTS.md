# AGENTS.md — StartTest

## Project Overview

Automation framework using **pytest** + **Selenium** + **ScreenPlay pattern**. Framework for web testing with custom actors, JSON-based config management, and a custom HTML element library (`third_party/webfmr`).

## Key Commands

| Command | Purpose |
|---------|---------|
| `pytest` | Run all tests |
| `pytest try/` | Run framework tool tests |
| `pytest tests/` | Run business/QA tests |
| `pytest -v` | Verbose output |
| `python test.bat` | Windows test runner |

## Project Structure

```
STARTEST/
├── config/                 # Environment configs (JSON)
│   ├── env.json           # Global config (default_env, browser, url)
│   ├── dev.json           # Development environment
│   ├── test.json          # Test environment
│   ├── stg.json           # Staging environment
│   └── prd.json           # Production environment
├── src/
│   ├── actor/             # ScreenPlay actors (Actor base + specific actors)
│   ├── context/           # ScreenPlay context (POMs, Interactions, Skills)
│   │   ├── api/           # REST API context
│   │   ├── pay_core/      # PayCore API context
│   │   └── webui/         # Web UI context
│   └── tools/             # Framework utilities
│       ├── config_manager.py   # JSON config loader
│       ├── httprequest/        # HTTP request utilities
│       ├── strdata/            # JsonManager for JSON manipulation
│       ├── files/              # File utilities
│       └── array_tools.py      # Array comparison tools
├── third_party/webfmr/    # Custom HTML element library (Selenium wrapper)
├── try/                    # Framework tool tests
├── tests/                 # Business/QA tests
├── app/                   # Bots and special scripts
└── conftest.py           # Pytest fixtures (browser, env_settings, auth_service)
```

## Code Conventions

### Configuration Keys
- All JSON config keys use **lowercase** (e.g., `default_env`, `base_url`)
- Environment files: `dev.json`, `test.json`, `stg.json`, `prd.json`

### Naming Conventions
- Classes: `PascalCase` (e.g., `JsonManager`, `TransactionActor`)
- Methods: `snake_case` (e.g., `set_amount`, `login_with_merchant`)
- Config files: `snake_case.json` (e.g., `env.json`, `dev.json`)

### ScreenPlay Pattern
- **Actors**: Located in `src/actor/`
- **POMs**: Located in `src/context/*/sp_poms/`
- **Interactions**: Located in `src/context/*/sp_interactions/`
- **Skills/Tasks**: Located in `src/context/*/sp_skills/` and `sp_tasks/`

### Import Pattern
```python
from src.tools.config_manager import ConfigManager
from src.tools.strdata.jsonmanager import JsonManager
```

## Testing

### Run Framework Tests
```bash
pytest try/ -v
```

### Run Specific Test
```bash
pytest try/test_base.py::test_json_manager -v
```

### Test Structure
- `try/` — Tests for framework tools (JsonManager, HTTP requests, etc.)
- `tests/` — Tests for business logic (actual QA test cases)

## Configuration System

### Config Manager
Uses `JsonManager` to load and merge JSON configs:
1. Load `config/env.json` (base config)
2. Merge environment-specific file (`config/dev.json`, etc.)
3. Override with environment variables if needed

### Environment Selection
Set via `ENV` environment variable or `default_env` in `env.json`:
```bash
set ENV=test
pytest
```

## Important Notes

- **Actor corruption**: `merchant_actor.py` had corrupted content, was restored from backup
- **Config migration**: Original `.env` and Python config files moved to `config/backup/`
- **JSON keys**: Always use lowercase keys in JSON files to match config_manager expectations
- **Browser tests**: Require WebDriver setup (Chrome/Firefox)