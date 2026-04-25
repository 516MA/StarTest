# src/context/pay_core/api/sp_asserts/eval.py
from abc import ABC, abstractmethod

class Eval(ABC):
    # @method __init__
    # @description Constructor to set the expected criteria for the evaluation.
    # @param expected_value any The reference value to compare against.
    def __init__(self, expected_value = None, error_msg = None):
        self._expected = expected_value
        self._error_msg = error_msg
        self._error = None
        self._error = None
        self._success = False
        self._executed = False
    
    # @method set_expected
    # @description It specify the expected result
    # @param any It is the expected va;ue of the verification
    def set_expected( self, expected_value: any ):
        self._expected = expected_value

    # @method set_error_msg
    # @description It specify the error message in the case the evaluation fail.
    # @param msg string It is text for the error message.
    def set_error_msg( self, msg ):
        self._error_msg = msg

    # @method error
    # @description It return the curent error message
    # @return str It is the error message
    def error(self):
        return self._error_msg
    
    # @method success
    # @description It return the curent error message
    # @return str It is the error message
    def is_pass(self):
        return self._success
    
    # @method evaluate
    # @description It to apply a specific evaluation logic.
    # @param actual_value any The real value obtained from the execution.
    # @return str Returns a string with the error description if it fails, otherwise None.
    def evaluate(self, actual_value) -> str:
        self._success = False
        self._executed = False
        res = self._evaluate( actual_value)
        self._executed = True
        if( res is None):
            self._success = True
        return res
    
    # @method _evaluate
    # @description Abstract method to apply a specific evaluation logic.
    # @param actual_value any The real value obtained from the execution.
    # @return str Returns a string with the error description if it fails, otherwise None.
    @abstractmethod
    def _evaluate(self, actual_value) -> str:
        pass