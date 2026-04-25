from .transaction_actor import Transaction_Actor
from src.tools.numericutils import NumericUtils
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.config_manager import settings as global_config


# @class Transaction_Plus_Actor
# @description It is manage the data related to the transaction actor
class Transaction_Plus_Actor( Transaction_Actor ):

    _BANK_ACCOUNT_ID_PATH = "bankAccountId"
    _AMOUNT_PATH = "amount/amount"
    _TIP_PATH = "attributes/tip/selection/tipAmount"
    _TOTAL_AMOUNT_PATH = "attributes/tip/selection/totalAmount"
    _MERCHANT_ID = "merchantId"

    # @method __init__
    # @description Default constructor
    def __init__(self):
        super().__init__()
        self._attrs = JsonManager({                
            "bankAccountId": "----",
            "merchantId": "----",
            "attributes": {
                "ATTRIBUTE NAME": {
                    "value": "ATTRIBUTE VALUE",
                    "description": "ATTRIBUTE DESCRIPTION"
                },
                "tip": {
                    "selection": {
                        "tipAmount": 0,
                        "label": "$0.01",
                        "totalAmount": "0.0"
                    }
                }
            },
            "referenceId": "0123456789",
            "amount": {
                "amount" : 0,
                "currency" : "USD"
            }
        })
        current_env = global_config.get()
        self.set_merchant_id( current_env.MERCHANT_ID )
        self.set_bank_account_id( current_env.BANK_ACCOUNT_ID )
    
    # @method 
    # @description
    # @return 
    def get_total_amount(self):
        amount =  self._attrs.get( Transaction_Actor._TOTAL_AMOUNT_PATH )
        return amount
    
    # @method 
    # @description
    # @param 
    def _set_total_amount( self ) -> bool:
        dollars = self.get_amount() + self.get_tip()
        dollars = NumericUtils.to_price_format( dollars )
        self._attrs.set( Transaction_Actor._TOTAL_AMOUNT_PATH, dollars)
        return True

     # @method 
    # @description
    # @param 
    def set_amount( self, dollars ) -> bool:
        if ( dollars is None ):
            return False
        dollars = int(dollars * 100)
        self._attrs.set( Transaction_Actor._AMOUNT_PATH , dollars)
        self._set_total_amount()
        return True

    # @method 
    # @description
    # @return 
    def get_amount(self):
        amount =  self._attrs.get( Transaction_Actor._AMOUNT_PATH )
        if( amount is None ):
            amount = 0.0
        amount = amount / 100
        return amount
        
    # @method 
    # @description
    # @param 
    def set_tip( self, dollars ) -> bool:
        if ( dollars is None ):
            return False
        self._attrs.set( Transaction_Actor._TIP_PATH, dollars)
        self._set_total_amount()
        return True

    # @method 
    # @description
    # @return 
    def get_tip(self):
        amount =  self._attrs.get( Transaction_Actor._TIP_PATH )
        if( amount is None ):
            amount = 0.0
        return amount

    # @method clone
    # @description It return a new version of the actor.
    # @return Actor It is the neew actor with the same data of the current actor.
    def clone( self ):
        return Transaction_Plus_Actor( self._attrs.clone() )

        