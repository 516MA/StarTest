import pytest
from src.tools.strdata.jsonmanager import JsonManager
from src.actor.transaction_actor import Transaction_Actor

def test_Transaction_Actor_default_constructor():
    print("\nTEST: test_Transaction_Actor_default_constructor")
    target = Transaction_Actor()
    print( "    " + target.to_str() )

def test_Transaction_Actor_amount():
    print("vTEST: test_Transaction_Actor_amount")
    exp = 40
    target = Transaction_Actor()
    target.set_amount( exp )
    cur = target.get_amount()
    print( "    " + target.to_str() )
    assert exp == cur, "The current and the expected amount are different."

def test_Transaction_Actor_amount():
    print("\nTEST: test_Transaction_Actor_amount")
    exp = 40
    target = Transaction_Actor()
    target.set_amount( exp )
    cur = target.get_amount()
    print( "    " + target.to_str() )
    assert exp == cur, "The current and the expected amount are different."

    total = target.get_total_amount()
    assert exp == total, f"The total amount amount are different. cur({total}) !+ total({exp})"


def test_Transaction_Actor_tip():
    print("\nTEST: test_Transaction_Actor_tip")
    exp = 40
    target = Transaction_Actor()
    target.set_tip( exp )
    cur = target.get_tip()
    print( "    " + target.to_str() )
    assert exp == cur, "The current and the expected amount are different."

    total = target.get_total_amount()
    assert exp == total, f"The total amount amount are different. cur({total}) !+ total({exp})"

def test_Transaction_Actor_amount():
    print("\nTEST: test_Transaction_Actor_amount")
    exp = 40
    tip = 5
    target = Transaction_Actor()
    target.set_amount( exp )
    target.set_tip( tip )

    cur_amount = target.get_amount()
    cur_tip = target.get_tip

    print( "    " + target.to_str() )
    assert exp == cur_amount, "The current and the expected amount are different."


    total_exp = exp + tip
    cur_total = target.get_total_amount()
    assert total_exp == cur_total, f"The total amount amount are different. cur({cur_total}) !+ total({total_exp})"

def test_Transaction_Actor_bank_account():
    print("\nTEST: test_Transaction_Actor_bank_account")
    exp = 1234
    target = Transaction_Actor()
    target.set_bank_account_id( exp )
    cur = target.get_bank_account_id()
    print( "    " + target.to_str() )
    assert exp == cur, "The current and the expected amount are different."

def test_Transaction_Actor_merchant_id():
    print("\nTEST: test_Transaction_Actor_merchant_id")
    exp = 1234
    target = Transaction_Actor()
    target.set_merchant_id( exp )
    cur = target.get_merchant_id()
    print( "    " + target.to_str() )
    assert exp == cur, "The current and the expected amount are different."

