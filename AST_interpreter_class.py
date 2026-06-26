import AST_visitor_class
from token_classes import TokenType
from exception_classes import RuntimeError, ReturnException
from AST_node_classes import *
from BAFEL_structures import Function, Doctrine, Array, Void

class Interpreter(AST_visitor_class.AST_visitor):
    # Void variable representing a null value
    void = Void()

    def __init__(self):
        # Define the interpreter attributes
        self.output = ""
        self.environment = {}
        self.environment_stack = []

    def evaluate(self, node):
        # Start evaluation by accepting the node (this calls the appropriate visit method)
        return node.accept(self)
    
    # Reset the interpreter
    def reset(self):
        self.output = ""
        self.environment = {}
        self.environment_stack = []

    # Method for visiting an output statement
    def visit_output(self, output):
        # Add the expression to the output statement
        self.output += str(self.evaluate(output.expression)) + "\n"

    # Method for visiting a program node
    def visit_program(self, program):
        try:
            self.execute_block(program.statements)
        except ReturnException as e: # catch any stray return statements
            raise RuntimeError("Unexpected return statement", e.line)
        self.output = self.output[:-1] # remove the final new line from the output string

    # Method for visiting a decree (variable declaration) node
    def visit_decree(self, decree):
        # Extract the variable name from the identifier token
        name = decree.identifier.lexeme
        # Check if the variable name has already been declared in the current environment
        if name in self.environment:
            raise RuntimeError(f"Variable with identifier \"{name}\" has already been decreed.", decree.identifier.line)
        # If the variable declaration has an initialiser
        if decree.initialiser:
            # If the variable is sealed (i.e., declared as a constant)
            if decree.seal:
                # Store it in the environment as a constant (True) with its initial value
                self.environment[name] = (True, self.evaluate(decree.initialiser))
            else:
                # Store it as a mutable variable (False) with its initial value
                self.environment[name] = (False, self.evaluate(decree.initialiser))
        else:
            # If the variable is sealed but has no initialiser, raise an error
            # Constants must be given a value when declared
            if decree.seal:
                raise RuntimeError("Decreeing a constant requires an initialiser.", decree.identifier.line)
            else:
                # Otherwise, declare a mutable variable with a default value of void
                self.environment[name] = (False, None)

    # Method for visiting a block node
    def visit_block(self, block):
        self.execute_block(block.statements)

    # Method for visiting a while loop node
    def visit_while(self, _while):
        while self.is_truthy(self.evaluate(_while.condition)):  # Check if condition is truthy
            self.evaluate(_while.body)  # Execute body if condition is truthy

    # Method for visiting a return statement node
    def visit_return(self, _return):
        raise ReturnException(_return.token.line)

    # Method for visiting an if statement node
    def visit_if(self, _if):
        condition = self.evaluate(_if.condition)
        if self.is_truthy(condition):  # Check if condition is truthy
            self.evaluate(_if.if_branch)
        elif _if.else_branch:
            self.evaluate(_if.else_branch)

    # Method for visiting a switch statement node
    def visit_switch(self, switch):
        # Evaluate the switch value
        condition = self.evaluate(switch.value)
        # Iterate through the cases comparing the evaluation of each case value to the switch value
        for case in switch.cases:
            if self.evaluate(case.value) == condition:
                # If a value matches execute that case body and return out of the switch node
                self.evaluate(case.body)
                return
        # If there is a default case execute it
        if switch.default:
            self.evaluate(switch.default)

    # Method for visiting a case node
    def visit_case(self, case):
        # In a switch case, case evaluation is handled within visit_switch
        pass

    # Method for visiting an assignment node
    def visit_assignment(self, assignment):
        value = None  # Will store the result of evaluating the right-hand side
        # Check if the target of assignment is a variable (not, e.g., array access)
        if isinstance(assignment.variable, AST_variable):
            name = assignment.variable.identifier.lexeme
            # Ensure the variable has already been declared
            if name in self.environment:
                is_constant = self.environment[name][0]
                # Prevent reassignment if the variable is sealed (a constant)
                if is_constant:
                    raise RuntimeError("Variable is a constant and cannot be reassigned.", assignment.variable.identifier.line)
                # Evaluate the new value and store it
                value = self.evaluate(assignment.value)
                self.environment[name] = (False, value)
            else:
                # Variable wasn't declared before assignment
                raise RuntimeError(f"Variable with identifier \"{name}\" has not been decreed.", assignment.variable.identifier.line)
        # Handle assignment where the target is a doctrine attribute (e.g., x.y = value)
        elif isinstance(assignment.variable, AST_doctrine_call):
            # Prevent assignments to expressions like (f()).x = y
            # Doctrine calls can't involve a function call in the parent
            if self.has_function_call(assignment.variable):
                raise RuntimeError("Invalid assignment target.", assignment.variable.token.line)
            # Evaluate the parent expression to get the doctrine object
            doctrine = self.evaluate(assignment.variable.parent)
            # Check that the parent is a valid Doctrine instance
            if isinstance(doctrine, Doctrine):
                # Evaluate the value and set it in the doctrine under the specified attribute name
                value = self.evaluate(assignment.value)
                doctrine.set(assignment.variable.child, value)
            else:
                # Raise an error if trying to assign an attribute to a non-doctrine object
                raise RuntimeError("Cannot access variable attributes as it isn't a doctrine.", assignment.variable.token.line)
        elif isinstance(assignment.variable, AST_array_call):
            # Handle assignment to a specific element within an array (e.g., arr[2] = value)
            # Evaluate the index expression
            index = self.evaluate(assignment.variable.address)
            # Ensure the index is a number
            if not isinstance(index, float):
                raise RuntimeError("Array address must be number type.", assignment.variable.token.line)
            # Ensure the index is a whole number (integer-like float)
            elif not index.is_integer():
                raise RuntimeError("Array address must be an integer.", assignment.variable.token.line)
            # Evaluate the variable holding the array
            array = self.evaluate(assignment.variable.variable)
            # Check that the variable is actually an Array instance
            if isinstance(array, Array):
                # Evaluate the value to assign
                value = self.evaluate(assignment.value)
                # Assign the value to the array at the given index
                array.set(index, value, assignment.variable.token.line)
            else:
                # Error if the target isn't actually an array
                raise RuntimeError("Cannot access address since variable isn't an array", assignment.variable.token.line)
        return value  # return the assigned value in case it's needed elsewhere


    def visit_binary_operator(self, binary_operator):
        # Evaluate the left and right operands for the binary operation
        left = self.evaluate(binary_operator.left)
        right = self.evaluate(binary_operator.right)
        
        line = binary_operator.operator.line

        # Match the operator type and perform the appropriate operation
        match (binary_operator.operator.type):
            case TokenType.PLUS:
                # Ensure both operands are numbers and perform addition
                self.check_number_operands(left, right, line)
                return left + right
            case TokenType.MINUS:
                # Ensure both operands are numbers and perform subtraction
                self.check_number_operands(left, right, line)
                return left - right
            case TokenType.STAR:
                # Ensure both operands are numbers and perform multiplication
                self.check_number_operands(left, right, line)
                return left * right
            case TokenType.SLASH:
                # Ensure both operands are numbers and perform division
                # Check for division by zero
                self.check_number_operands(left, right, line)
                if right == 0: raise RuntimeError("Division by zero.", binary_operator.operator.line)
                return left / right 
            case TokenType.EQUAL:
                # Perform equality check
                return left == right
            case TokenType.LESS:
                # Ensure both operands are numbers and perform less-than check
                self.check_number_operands(left, right, line)
                return left < right
            case TokenType.LESS_EQUAL:
                # Ensure both operands are numbers and perform less-than or equal check
                self.check_number_operands(left, right, line)
                return left <= right
            case TokenType.GREATER:
                # Ensure both operands are numbers and perform greater-than check
                self.check_number_operands(left, right, line)
                return left > right
            case TokenType.GREATER_EQUAL:
                # Ensure both operands are numbers and perform greater-than or equal check
                self.check_number_operands(left, right, line)
                return left >= right
            case TokenType.AND:
                # Perform logical AND operation (check if both operands are truthy)
                return self.is_truthy(left) and self.is_truthy(right)
            case TokenType.OR:
                # Perform logical OR operation (check if at least one operand is truthy)
                return self.is_truthy(left) or self.is_truthy(right)
            case _:
                # Return None if no matching operator type is found
                return None

    # Method for visiting a unary operator node
    def visit_unary_operator(self, unary_operator):
        # Evaluate the operand expression first
        expression = self.evaluate(unary_operator.expression)
        match (unary_operator.operator.type):
            case TokenType.MINUS:
                # Check if the operand is a number before applying negation
                if not isinstance(expression, float):
                    raise RuntimeError(
                        f"Operand must be a number, but got {type(expression).__name__}",
                        unary_operator.operator.line
                    )
                return -expression
            case TokenType.NOT:
                # Apply logical NOT using is_truthy helper
                return not self.is_truthy(expression)
            case _:
                # If operator type is unrecognized, return None (shouldn’t happen in valid code)
                return None

    # Method for visiting a doctrine call node (e.g., accessing an attribute from a doctrine)
    def visit_doctrine_call(self, doctrine_call):
        # Evaluate the parent expression to obtain the doctrine object
        doctrine = self.evaluate(doctrine_call.parent)
        # Ensure the result is a Doctrine before attempting to access its attribute
        if isinstance(doctrine, Doctrine):
            # Get the attribute using the child token (attribute name)
            return doctrine.get(doctrine_call.child)
        else:
            # Raise an error if the parent is not a valid Doctrine instance
            raise RuntimeError("Cannot access variable attributes as it isn't a doctrine.", doctrine_call.token)

    # Method for visiting a doctrine node (i.e., creating a new doctrine object)
    def visit_doctrine(self, doctrine):
        # Evaluate the prototype expression first
        # This allows doctrines to inherit attributes from an existing doctrine
        return Doctrine(self.evaluate(doctrine.prototype))

    # Method for visiting a charter node (i.e., populating a doctrine with attributes)
    def visit_charter(self, charter):
        # Evaluate the expression to get the target doctrine object
        doctrine = self.evaluate(charter.doctrine)
        # Ensure the target is indeed a Doctrine instance
        if isinstance(doctrine, Doctrine):
            # Charter the doctrine with the list of declarations (attributes)
            # This populates the doctrine using the interpreter's environment mechanism
            doctrine.charter(self, charter.declarations)
        else:
            # Raise an error if the charter target is not a valid Doctrine
            raise RuntimeError("Can only use charter keyword followed by a doctrine variable.", charter.token.line)

    # Method for visiting a function node
    def visit_function(self, function):
        return Function(function) 

    # Method for visiting an array node
    def visit_array(self, array):
        # Evaluate the size expression
        size = self.evaluate(array.size)
        # Ensure the size is a number
        if not isinstance(size, float):
            raise RuntimeError("Array size must be number type.", array.token.line)
        # Ensure the size is a whole number (integer-like float)
        elif not size.is_integer():
            raise RuntimeError("Array size must be an integer.", array.token.line)
        # Return a new Array instance with the given size
        return Array(size)


    # Method for visiting a function call node
    def visit_function_call(self, function_call):
        # Evaluate the function variable to get the actual function
        function = self.evaluate(function_call.variable)
        if isinstance(function, Function):
            # Return the function call taking the interpreter and evaluated arguments as arguments
            return function.call(self, [self.evaluate(argument) for argument in function_call.arguments], function_call.token)
        else:
            # If the variable isn't a function raise an error
            raise RuntimeError("Cannot call variable as it isn't a function.", function_call.token.line)

    # Method for visiting an array call node
    def visit_array_call(self, array_call):
        # Handle retrieval of a value from an array (e.g., arr[2])
        # Evaluate the index expression
        index = self.evaluate(array_call.address)
        # Ensure the index is a number
        if not isinstance(index, float):
            raise RuntimeError("Array address must be number type.", array_call.token.line)
        # Ensure the index is a whole number (integer-like float)
        elif not index.is_integer():
            raise RuntimeError("Array address must be an integer.", array_call.token.line)
        # Evaluate the variable expected to hold the array
        array = self.evaluate(array_call.variable)
        # Check that the variable is actually an Array instance
        if isinstance(array, Array):
            # Return the value at the given index
            return array.get(index, array_call.token.line)
        else:
            # Error if the target isn't actually an array
            raise RuntimeError("Cannot access address since variable isn't an array", array_call.token.line)

    # Method for visiting a variable node
    def visit_variable(self, variable):
        # Extract the variable name from the identifier token
        name = variable.identifier.lexeme
        # Check if the variable exists in the current environment
        if name in self.environment:
            # Return the variable's value (or its constant flag and value if stored as a tuple)
            return self.environment[name][1]
        else:
            # Raise an error if the variable hasn't been declared with a decree
            raise RuntimeError(f"Variable with identifier \"{name}\" hasn't been decreed.", variable.identifier.line)

    # Method for visiting a literal value node
    def visit_literal(self, literal):
        # If the literal value is None return void
        # Return the literal value (e.g., a number or string)
        return literal.value

    # Method for visiting a grouping node
    def visit_grouping(self, grouping):
        # Evaluate the grouped expression
        return self.evaluate(grouping.expression)
    
    # Helper method to check if a value is truthy
    def is_truthy(self, value):
        if value is None:  # In this language, void is considered falsy
            return False
        if isinstance(value, bool):  # Only False is falsy, True is truthy
            return value
        if value == 0: # In this language, zero is considered falsy
            return False
        if value == "": # In this language, empty strings are considered falsy
            return False
        return True  # Otherwise, non-zero numbers or non-empty strings/objects are truthy

    # Helper method to execute a block of statements
    def execute_block(self, block):
        for statement in block:
            self.evaluate(statement)
    
    # Helper method to check both operands are numbers
    def check_number_operands(self, left, right, line):
        # Check if the left operand is a number
        if not isinstance(left, float):
            raise RuntimeError(f"Operand must be a number, but got {type(left).__name__}", line)
        
        # Check if the right operand is a number
        if not isinstance(right, float):
            raise RuntimeError(f"Operand must be a number, but got {type(right).__name__}", line)
        
    # Helper method to check a call chain doesn't involve any function calls
    def has_function_call(self, node):
        while not isinstance(node, AST_variable):
            if isinstance(node, AST_array_call):
                node = node.variable
            elif isinstance(node, AST_doctrine_call):
                node = node.parent
            else:
                return True
        return False
    
    # Helper method to add a new environment
    def push_environment(self, environment):
        self.environment_stack.append(self.environment)
        self.environment = environment
    
    # Helper method to remove the current environment
    def pop_environment(self):
        if len(self.environment_stack) == 0: return None
        self.environment = self.environment_stack.pop()