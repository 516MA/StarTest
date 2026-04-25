from .eval import Eval

# @class Eval_Equal_Value
# @description It evaluea if the current result with expected result
class Eval_Equal_Value(Eval):
    # @method __init__
    # @description Constructor to set the expected HTTP status code.
    # @param expected_value int The expected status code (e.g., 200).
    # @param error_msg str Custom error message if evaluation fails.
    def __init__(self, expected_value, error_msg="Status code mismatch"):
        super().__init__(expected_value, error_msg)    # @method _evaluate
    # @description Abstract method to apply a specific evaluation logic.
    # @param actual_value any The real value obtained from the execution.
    # @return any Returns a string with the error description if it fails, otherwise None.
    def _evaluate(self, current_value) -> str:
        if self._path is None:
            return "Evaluation path is not defined"
        
        expected = self._expected.get(self._path)
        if expected is None and current_value is None:
            return None
        
        if expected is None:
            return "The expected result is None "
        
        if current_value is None:
            return "The current value is None"
        
        if current_value == expected:
            return None
        return f"The values are different. cur:[{current_value}] exp:[{expected}]"
        