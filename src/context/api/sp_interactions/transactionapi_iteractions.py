from src.tools.strdata.jsonmanager import JsonManager
from src.context.pay_core.api.sp_poms.transactionapi_pom import TransactionApi_Pom
from src.asserts.api.result import Result
from src.actor.merchant_actor import Merchant_Actor
from src.actor.transaction_actor import Transaction_Actor
#########################################
try:
    import pytest
except ImportError:
    pytest = None
########################################

class TransactionApi_Interactions:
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
    def create_transaction( 
                          transaction :Transaction_Actor, 
                           merchant :Merchant_Actor 
                           )  -> Result:
        print("\n====== Interaction: Create transaction")
        if( transaction is None ):
            msg = "( TransactionApi_Interactions - create_transaction ): It is not possible do a transaction without a transaction."
            data = JsonManager()
            data.set("status_code", -1)
            data.set( "data/error/message", msg )
            return Result.Fail( msg, data)
        
        if ( merchant is None ):
            msg = "( TransactionApi_Interactions - create_transaction ): It is not possible do a transaction without a merchant."
            data = JsonManager()
            data.set("status_code", -1)
            data.set( "data/error/message", msg )
            return Result.Fail( msg, data)
        # 
        #token = merchant.get_token_user_for_merchant()
        #if( token is None):
        #    msg = "( TransactionApi_Interactions - create_transaction ): It is not posible do a transaction without a merchant."
        #    data = JsonManager()
        #    data.set("status_code", -1)
        #    data.set( "data/error/message", msg )
        #    return Result.Fail( msg, data)
        

        request = TransactionApi_Pom( transaction.get_attributes() )
        
        request.set_header( "authorization", "Bearer " + merchant.get_token_user_for_merchant() )
        result = request.do_transaction()
        return result


    
