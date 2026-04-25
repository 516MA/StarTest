# src/context/pay_core/api/sp_asserts/eval_statuscode_equal.py
from .eval import Eval

class Eval_Status_Code_Equal(Eval):
    # @method __init__
    # @description Constructor to set the expected HTTP status code.
    # @param expected_value int The expected status code (e.g., 200).
    # @param error_msg str Custom error message if evaluation fails.
    def __init__(self, expected_value, error_msg="Status code mismatch"):
        super().__init__(expected_value, error_msg)

    # @method _evaluate
    # @description Compares the actual status code with the expected one, handling type conversion.
    # @param actual_value any The status code received from the API.
    # @return str Returns the error message if codes don't match, otherwise None.
    def _evaluate(self, actual_value) -> str:
        try:
            actual = int(actual_value)
            if actual != self._expected:
                return f"{self._error_msg}: Expected {self._expected} but got {actual}"
        except (ValueError, TypeError):
            return f"{self._error_msg}: Invalid status code format ({actual_value})"
        return None