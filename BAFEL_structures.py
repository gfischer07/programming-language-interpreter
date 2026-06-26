from exception_classes import ReturnException, RuntimeError

class Function():
    def __init__(self, function):
        # Initialize the Function object with the provided function details
        self.function = function
        # Set the number of parameters the function expects based on the function's parameters
        self.num_parameters = len(function.parameters)

    def call(self, interpreter, arguments, token):
        # Create a new environment to map function parameters to arguments
        environment = {}
        num_arguments = len(arguments)
        # Check if the number of arguments matches the function's expected number of parameters
        if num_arguments != self.num_parameters:
            raise RuntimeError(
                f"Function takes {str(self.num_parameters)} arguments but {str(num_arguments)} given.", 
                token.line
            )
        # Bind the arguments to the function parameters in the environment
        for i in range(num_arguments):
            environment[self.function.parameters[i].lexeme] = (False, arguments[i])
        # Create a new environment for the function's execution
        interpreter.push_environment(environment)
        try:
            # Evaluate the function body, which may contain return statements
            for statement in self.function.body:
                interpreter.evaluate(statement)
        except ReturnException:
            # If a return statement is encountered, no further evaluation is needed in the body
            pass
        # After function body evaluation, evaluate the return value defined after the body
        value = interpreter.evaluate(self.function.value)
        # Remove the environment to clean up after the function execution
        interpreter.pop_environment()
        # Return the evaluated value (or result from the return statement)
        return value
    
    # Method to override how function objects are converted to a string by python
    def __str__(self):
        return f"Function with {str(self.num_parameters)} parameters" 

class Doctrine():
    def __init__(self, prototype):
        # Stores attributes as a dictionary with structure: name -> (is_constant, value)
        self.attributes = {}
        # Each doctrine starts with a 'proto' field pointing to its prototype
        # Enables prototype-based inheritance through lookup chains
        self.attributes["proto"] = (True, prototype)
        
    def charter(self, interpreter, body):
        # Temporarily push doctrine's attributes into the interpreter environment
        # This allows 'decree' statements to populate the doctrine
        interpreter.push_environment(self.attributes)
        try:
            # Evaluate all declarations provided in the doctrine body
            # These will mutate the attributes dictionary
            for declaration in body:
                interpreter.evaluate(declaration)
        except RuntimeError as e:
            # Handle name clashes more helpfully than the generic message
            if e.message == "Variable with this identifier has already been decreed.":
                raise RuntimeError("Doctrine already knows an attribute by this name.", e.line)
            else:
                raise RuntimeError(e.message, e.line)
        # Pop the temporary environment to restore previous scope
        interpreter.pop_environment()

    def get(self, child):
        # Access a doctrine attribute by name (from a token's lexeme)
        name = child.lexeme
        if name in self.attributes:
            return self.attributes[name][1]  # Return value only; ignore constant flag
        else:
            prototype = self.attributes["proto"][1]
            # Recursively check the prototype if attribute not found
            if isinstance(prototype, Doctrine):
                return prototype.get(child)
            # If prototype chain is exhausted, raise an error
            raise RuntimeError(f"Doctrine does not have attribute by name: {name}.", child.line)

    def set(self, child, value):
        # Attempt to update an attribute (if not constant)
        name = child.lexeme
        if name in self.attributes:
            is_constant = self.attributes[name][0]
            if is_constant:
                # Prevent mutation of constants
                raise RuntimeError(f"Doctrine attribute {name} is a constant.", child.line)
            # Update value and retain constant=False
            self.attributes[name] = (False, value)
        else:
            # Setting unknown attributes is disallowed
            raise RuntimeError(f"Doctrine does not have attribute by name: {name}.", child.line)
    
    # Method to override how doctrine objects are converted to strings by python
    def __str__(self):
        return "Doctrine" + str(self.attributes)
        

class Array():
    def __init__(self, size):
        # Ensure size is treated as an integer
        size = int(size)
        # Create an internal array filled with None
        self.array = [None] * size
        # Store the size for bounds checking
        self.size = size
    
    def set(self, address, value, line):
        # Convert address to integer (just in case)
        address = int(address)
        # Raise an error if the address is out of bounds
        if address >= self.size:
            raise RuntimeError("Array address is greater than array size.", line)
        # Store the value at the given address
        self.array[address] = value

    def get(self, address, line):
        # Convert address to integer (just in case)
        address = int(address)
        # Raise an error if the address is out of bounds
        if address >= self.size:
            raise RuntimeError("Array address is greater than array size.", line)
        # Return the value at the given address
        return self.array[address]
    
    # Method to override how array objects are converted to a string by python
    def __str__(self):
        return str(self.array)

class Void():
    # Method to override how void objects are converted to a string by python
    def __str__():
        return "void"