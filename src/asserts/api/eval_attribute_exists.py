from .eval import Eval

class Eval_Attribute_Exists(Eval):
    # @method __init__
    # @description Constructor to set the expected criteria for the evaluation.
    # @param expected_value any The reference value to compare against.
    def __init__(self, expected_value = None, error_msg = None):
        super.__init__(expected_value , error_msg )
        self._path = None

    # @method set_path
    # @description It specify the path of the attribute to compare.
    # @param path str It is the path of the attribute
    def set_path( self, path ):
        self._path = path

    # @method _evaluate
    # @description Abstract method to apply a specific evaluation logic.
    # @param actual_value any The real value obtained from the execution.
    # @return str Returns a string with the error description if it fails, otherwise None.
    def _evaluate(self, actual_value: any) -> str:
        self._expected
        if( actual_value in None ) and ( exp is None ):
            return None

        if( self._expected in None ):
            return None
        
        if( self._path in None ):
            return "The path of the attribute cannot be null."

        if( self._path == "" ):
            return "The path of the attribute cannot be empty."
        
        expected = self._expected.get( self._path )
        if( expected == actual_value ):
            return False
        return self._error_msg
        
        