import pytest
import sys
import os
from datetime import datetime

from src.tools.config_manager import settings as config_store
from src.tools.files.activity_log import ActivityLog
from src.tools.strdata.jsonmanager import JsonManager

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

ENV_CONFIG = JsonManager()
ENV_CONFIG.load("config/env.json")

SETTINGS = JsonManager()
SETTINGS.load("config/env.json")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call":
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            driver = item.funcargs.get("browser")
            if driver:
                screenshot = driver.get_screenshot_as_base64()
                html = (
                    f'<div><img src="data:image/png;base64,{screenshot}" alt="screenshot" '
                    'style="width:304px;height:228px;" '
                    'onclick="window.open(this.src)" align="right"/></div>'
                )
                extra.append(html)
    report.extra = extra


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default=ENV_CONFIG.get("default_env", "dev"),
        help="Entornos de ejecución: dev, test, stg, prod",
    )


@pytest.fixture(autouse=True)
def setup_log(request):
    logger = ActivityLog()
    logger.open(request.node.name)
    yield
    logger.close()


@pytest.fixture(scope="session", autouse=True)
def env_settings(request):
    env = request.config.getoption("--env").lower()
    config_file = os.path.join("config", f"{env}.json")

    if not os.path.exists(config_file):
        pytest.fail(f"Configuration file not found: {config_file}")

    config = JsonManager()
    config.load(config_file)

    host = config.get("host")
    if not host or not str(host).startswith("http"):
        pytest.fail(f"Config Error: 'host' in {env}.json must start with 'http'")

    config_store.load_config(env)
    return config


@pytest.fixture
def auth_service(env_settings):
    from src.context.api.sp_interactions.tokenapi_interactions import (
        TokenApi_Interactions,
    )

    return TokenApi_Interactions


from selenium import webdriver


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_ejemplo_con_fixture(browser):
    browser.get("http://192.168.0.26/")
    assert "Acceliot Edge Platform" in browser.title
