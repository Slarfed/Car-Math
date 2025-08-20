import operator
import random

class MathGenerator:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.op_symbol = '+'
        self.result = 0

    def generate_problem(self):
        # Define possible operators
        operators = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv
        }

        # Select two random numbers
        self.num1 = random.randint(1, 10)
        self.num2 = random.randint(1, 10)

        # Select a random operator
        self.op_symbol = random.choice(list(operators.keys()))
        op_function = operators[self.op_symbol]

        # Calculate the result
        self.result = op_function(self.num1, self.num2)
        if self.op_symbol == '/':
            self.result = round(self.result, 2)

    def generate_wrong_results(self):
        results = []
        correct_result = self.result
        results.append(correct_result)

        for i in range(0,3):
            value = correct_result + random.randint(-5,5)
            value = round(value,2)
            while value in results:
                value = correct_result + random.randint(-5, 5)
                value = round(value,2)
            results.append(value)

        random.shuffle(results)

        return results
