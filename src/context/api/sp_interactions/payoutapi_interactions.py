from src.tools.strdata.jsonmanager import JsonManager
from src.context.pay_core.api.sp_poms.payoutapi_pom import PayoutApi_Pom
from src.asserts.api.result import Result
from src.actor.merchant_actor import Merchant_Actor
from src.actor.payout_actor import Payout_Actor
#########################################
try:
    import pytest
except ImportError:
    pytest = None
########################################

class PayoutApi_Interactions:
    # @method 
    # @description 
    # @param 
    # @param 
    # @return 
    def __init__(self):
        pass
    
    # @method 
    # @description 
    # @param 
    # @param 
    # @return 
    @staticmethod
    def create_payout( 
                          payout :Payout_Actor, 
                           merchant :Merchant_Actor 
                           )  -> Result:
        print("\n====== Interaction: Create payout")
        if( payout is None ):
            msg = "( PayoutApi_Interactions - payout ): It is not possible do a payout without a payout."
            data = JsonManager()
            data.set("status_code", -1)
            data.set( "data/error/message", msg )
            return Result.Fail( msg, data)
        
        if ( merchant is None ):
            msg = "( PayoutApi_Interactions - create_payout ): It is not possible do a payout without a merchant."
            data = JsonManager()
            data.set("status_code", -1)
            data.set( "data/error/message", msg )
            return Result.Fail( msg, data)

        request = PayoutApi_Pom( payout.get_attributes() )

        request.set_header( "authorization", "Bearer " + merchant.get_token_merchant() )
        result = request.do_payout()
        return result


    
