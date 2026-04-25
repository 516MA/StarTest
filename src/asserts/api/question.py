from .result import Result
from .eval import Eval

class Question:
    # @method __init__
    # @description Constructor that defines the target to be questioned and initializes the evaluation list.
    # @param target any The object or data to apply the evaluations on.
    def __init__(self, target):
        self._target = target
        self._evaluations = []

    # @method add_eval
    # @description Adds an Eval object to the list of evaluations to be performed.
    # @param evaluation Eval An instance of a class inheriting from Eval.
    # @return Question Returns the current instance to allow method chaining.
    def add_eval(self, evaluation: Eval):
        if isinstance(evaluation, Eval):
            self._evaluations.append(evaluation)
        return self

    # @method remove_eval
    # @description Removes a specific Eval object from the evaluation list.
    # @param evaluation Eval The Eval instance to be removed.
    # @return None
    def remove_eval(self, evaluation: Eval) -> None:
        if evaluation in self._evaluations:
            self._evaluations.remove(evaluation)

    # @method ask
    # @description Performs all registered evaluations on the target and collects errors without stopping.
    # @return Result A Result object containing the consolidated outcome of all evaluations.
    def ask(self) -> Result:
        result = Result(self._target)
        
        for evaluation in self._evaluations:
            error_message = evaluation.evaluate(self._target)
            if error_message:
                result.add_error(error_message)
                
        return result