import pytest
import time
from src.sf_web.starflex import StarFlex

@pytest.fixture
def starflex():
    return StarFlex()

@pytest.mark.smoke
@pytest.mark.login
def test_login(starflex):
    starflex.open()
    # starflex.login()
    # assert starflex.login.mUserName_input.exists()
    #time.sleep( 5000 )
    starflex.close()