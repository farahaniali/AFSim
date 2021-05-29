import string
from enum import Enum


class Rule:
    eval_string: string
    input1: object
    input2: object

    def evaluate(self):
        return self.eval_string(self.input1, self.input2)

    def eval_string(self, input1, input2):
        return exec(self.eval_string)
