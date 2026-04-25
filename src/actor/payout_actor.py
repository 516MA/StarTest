from .actor import Actor
from src.tools.numericutils import NumericUtils
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.config_manager import settings as global_config

# @class TransactionActor
# @description It is manage the data related to the transaction actor
class Payout_Actor(Actor):

    _BANK_ACCOUNT_ID = "bankAccountId"
    _AMOUNT = "amount/amount"
    _USER_ID = "userId"
    _MERCHANT_ID = "merchantId"

    # @method __init__
    # @description Default constructor
    def __init__(self):
        super().__init__()
        self._attrs = JsonManager({
            "userId": "---",
            "bankAccountId": "---",
            "amount": {
                "currency": "USD",
                "amount": 0
            },
            "merchantId" : "---",
            "referenceId": "newReferenceID-TestingEA"
        })
        current_env = global_config.get()
        self.set_merchant_id( current_env.MERCHANT_ID )
        self.set_bank_account_id( current_env.BANK_ACCOUNT_ID )
        self.set_user_id( current_env.USER_ID )
    
    # @method 
    # @description
    # @param 
    def set_user_id( self, user_id ) -> bool:
        if ( user_id is None ):
            return False
        self._attrs.set( Payout_Actor._USER_ID , user_id)
        return True

    # @method 
    # @description
    # @return 
    def get_user_id(self):
        amount =  self._attrs.get( Payout_Actor._USER_ID )
        if( amount is None ):
            amount = 0.0
        amount = amount / 100
        return amount

    # @method 
    # @description
    # @param 
    def set_amount( self, dollars ) -> bool:
        if ( dollars is None ):
            return False
        dollars = int(dollars * 100)
        self._attrs.set( Payout_Actor._AMOUNT , dollars)
        return True

    # @method 
    # @description
    # @return 
    def get_amount(self):
        amount =  self._attrs.get( Payout_Actor._AMOUNT )
        if( amount is None ):
            amount = 0.0
        amount = amount / 100
        return amount
        
    # @method 
    # @description
    # @param 
    def set_bank_account_id( self, bankAccountId ) -> bool:
        if ( bankAccountId is None ):
            return "null"
        self._attrs.set( Payout_Actor._BANK_ACCOUNT_ID, bankAccountId)
        return True
    
    # @method 
    # @description
    # @return 
    def get_bank_account_id( self ):
        return self._attrs.get( Payout_Actor._BANK_ACCOUNT_ID )
    
    # @method 
    # @description
    # @param 
    def set_merchant_id( self, merchantId ) -> bool:
        if ( merchantId is None ):
            return "null"
        self._attrs.set( Payout_Actor._MERCHANT_ID, merchantId)
        return True
    
    # @method 
    # @description
    # @return 
    def get_merchant_id( self ):
        return self._attrs.get( Payout_Actor._MERCHANT_ID )

    # @method clone
    # @description It return a new version of the actor.
    # @return Actor It is the neew actor with the same data of the current actor.
    def clone( self ):
        return Payout_Actor( self._attrs.clone() )

        