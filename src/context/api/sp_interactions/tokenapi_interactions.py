from src.tools.strdata.jsonmanager import JsonManager
from src.actor.merchant_actor import Merchant_Actor
from src.actor.transaction_actor import Transaction_Actor
from src.context.pay_core.api.sp_poms.tokenapi_pom import TokenApi_Pom
from src.asserts.api.result import Result


try:
    import pytest
except ImportError:
    pytest = None

class TokenApi_Interactions:
    def __init__(self):
        pass
    
    # @method login_with_merchant
    # @description It get the token for a merchant authentication.
    # @param mercahntActor MerchantActor It is the actor with the data for the authentication.
    # @return Result It contain the result of the transaction.
    @staticmethod
    def login_with_merchant( merchant: Merchant_Actor) -> Result:
        print("====== Interaction: Login token for Merchant")
        if( merchant is None):
            return False
        token = TokenApi_Pom()
        res = token.get_token(
            merchant.get_user(),
            merchant.get_password(),
            merchant.get_merchant_id()
        )
        if( res.is_pass() ):
            merchant.set_token_merchant( res.get_value().get("data/token") )
        return res
    
    # @method login_with_merchant
    # @description It get the token for a merchant authentication.
    # @param mercahntActor MerchantActor It is the actor with the data for the authentication.
    # @return bool it is true then the authenticaton was success.
    @staticmethod
    def login_token_user_for_merchant( merchant: Merchant_Actor) -> Result:
        print("====== Interaction: Login token for userForMerchant")
        if ( merchant is None ):
            data = JsonManager()
            msg = "( login_token_user_for_merchant - do_transaction ): It is not posible do a transaction without a merchant."
            data.set("status_code", -1)
            data.set( "data/error/message", msg )
            return Result.Fail( msg, data)
        
        token = TokenApi_Pom()
        res = token.get_token(
            merchant.get_user(),
            merchant.get_password(),
            merchant.get_merchant_id(),
            merchant.get_user_id()
        )
        if( res.is_pass() ):
            merchant.set_token_user_for_merchant( res.get_value().get("data/token") )
        return res
