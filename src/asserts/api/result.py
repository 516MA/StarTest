from src.tools.array_tools import dict_to_json_str

class Result:
    # @method __init__
    # @description Constructor that initializes the result state and an empty unique error list.
    # @param value any The data or object that was evaluated.
    def __init__(self, success = True, error_msg = None,  value=None):
        self._success = success
        self._errors = []
        if( error_msg is not None ):
            self._errors.append( error_msg )
        self._value = value

    # @method add_error
    # @description Adds a unique error message to the list and marks the result as failed.
    # @param error_msg str The error message to be recorded.
    # @return None
    def add_error(self, error_msg: str) -> None:
        self._success = False
        if error_msg not in self._errors:
            self._errors.append(error_msg)

    # @method is_success
    # @description Returns the success status of the evaluation.
    # @return bool True if no errors were found, False otherwise.
    def is_pass(self) -> bool:
        return self._success

    # @method get_error
    # @description Returns all accumulated error messages in a single string.
    # @return str A comma-separated string of all errors.
    def get_error(self) -> str:
        return ", ".join(self._errors)

    # @method get_value
    # @description Returns the original data or target that was evaluated.
    # @return any The value associated with this result.
    def get_value(self) -> any:
        return self._value
    
    def to_json(self):
        return {
            "class" : "Result",
            "status": self._success,
            "Error": self.get_error(),
            "value": self._value
        }
    
    # @method to_str
    # @description Converts the to_json() result into a formatted JSON string.
    # @return string JSON representation.
    def to_str(self) -> str :
        errors = self.get_error()
        if( errors is None):
            errors = "null"
        if( self.get_value() is None):
            return '{ "class" : "Result", "status": ' + str(self._success) + ',"Error": ' + errors + ',"value": null}'
        return '{ "class" : "Result", "status": ' + str(self._success) + ',"Error": ' + errors + ',"value":' + self.get_value().to_str() + '}'

    ####################### Static Methods #####################
    # @method Success
    # @description It return Success Result.
    # @param It is the data related to the success.
    # @return Result It is a Resutl with succcess state.
    @staticmethod
    def Success( value ):
        return Result( True, None, value )
    
    # @method Fail
    # @description It return Fail Result,
    # @param It is the message realated to the fail state.
    # @param It is the data related to the fail state
    # @return Result It is a Result in Fail state.
    @staticmethod
    def Fail(error_msg, value):
        return Result( False, error_msg, value )
    
    # @method is_complete_success
    # @description It do a verificaton if a request has been executed and
    #              the status code of the request is a succes code.
    # @param resul Result It is the result object tp be evaluate after execute a http request
    # @return bool If the reult oarameters pasa all validation then the method retunr True.
    @staticmethod
    def is_complete_success( result:Result) -> bool:
        if( result is None):
            return False
        if( not result.is_pass()):
            return False
        value = result.get_value().get("status_code")
        if( value is None):
            return False
        return( (200 <= value) and ( value < 300) )
            

