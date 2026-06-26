# The base class of an interpreter error that other error types with inherit from
class InterpreterError(Exception):
    # The intitialiser which sets the message and line
    def __init__(self, message, line):
        self.message = message
        self.line = line

# Syntax error class
class SyntaxError(InterpreterError):
    # The string function which determines the value to be returned when a compile error is converted to a string
    def __str__(self):
        return "<SYNTAX ERROR> AT LINE " + str(self.line) + ": " + self.message

# Runtime error class
class RuntimeError(InterpreterError):
    # The string function which determines the value to be returned when the runtime error is converted to a string
    def __str__(self):
        return "<RUNTIME ERROR> AT LINE " + str(self.line) + ": " + self.message

# Return exception
class ReturnException(Exception):
    line = 0
    # Take the line of the return statement incase of errors
    def __init__(self, line):
        self.line = line