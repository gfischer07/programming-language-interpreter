from AST_visitor_class import AST_visitor

class Printer(AST_visitor):
    def __init__(self):
        # Tracks the current indentation level for pretty-printing nested blocks.
        self.indent = 0

    # Handles the top-level node of the AST, printing each statement in the program
    def visit_program(self, program):
        self.indent = 0  # Ensure we start printing from the base indentation level
        string = "Program:\n"
        for i in program.statements:
            # Visit each statement node in the top-level list and append it
            string += self.stringify(i) + "\n"
        # Remove the final newline to ensure clean output format
        string = string[:-1]
        return string

    # Handles a charter declaration, which represents a structured object with fields
    def visit_charter(self, charter):
        self.indent += 1  # Increase indent for the nested declarations
        string = "Charter with identifier: " + self.stringify(charter.doctrine) + "(\n"
        for i in charter.declarations:
            # Recursively stringify each declaration inside the charter, indented
            string += "\t" * self.indent + self.stringify(i) + "\n"
        self.indent -= 1  # Return to previous indentation level
        string += "\t" * self.indent + ")"
        return string

    # Prints a decree, which is a named function value with an optional initialiser
    def visit_decree(self, decree):
        string = "Decree with identifier: " + decree.identifier.lexeme + ", seal: " + str(decree.seal)
        if decree.initialiser:
            # If the decree has a starting value, include it
            string += ", initialiser: " + self.stringify(decree.initialiser)
        return string

    # Represents a fixed-size array declaration
    def visit_array(self, array):
        # Convert the array size expression into string form
        size = self.stringify(array.size)
        return "Array with size: " + size

    # Represents a block of statements enclosed in curly braces `{ ... }`
    def visit_block(self, block):
        string = "{\n"
        self.indent += 1  # Indent all statements within the block
        for i in block.statements:
            string += "\t" * self.indent + self.stringify(i) + "\n"
        self.indent -= 1  # Return to previous indent level after the block
        string += "\t" * self.indent + "}"
        return string

    # Represents a while loop with a condition and body
    def visit_while(self, while_):
        # Use prefix notation for condition and body for clarity
        return "While statement with condition: " + self.stringify(while_.condition) + ", body: " + self.stringify(while_.body)

    # Represents a return statement
    def visit_return(self, return_):
        return "Return statement"

    # Represents a conditional if-else structure
    def visit_if(self, if_):
        string = "If statement with condition: " + self.stringify(if_.condition) + ", if branch: " + self.stringify(if_.if_branch)
        if if_.else_branch:
            # Only add else if it's present to avoid printing null/None
            string += ", else branch: " + self.stringify(if_.else_branch)
        return string

    # Represents a switch-case structure (multiple branches from a single condition)
    def visit_switch(self, switch):
        string = "Switch statement with value: " + self.stringify(switch.value) + ", body: (\n"
        self.indent += 1  # Indent all case branches
        for i in switch.cases:
            string += "\t" * self.indent + self.stringify(i) + "\n"
        self.indent -= 1
        string += "\t" * self.indent + ")"
        return string

    # Handles individual case statements within a switch
    def visit_case(self, case):
        # Print the case label and its body block
        return "Case with value: " + self.stringify(case.value) + ", body: " + self.stringify(case.body)

    # Represents an assignment operation (e.g., x = 10)
    def visit_assignment(self, assignment):
        return "Assignment (" + self.stringify(assignment.variable) + ", " + self.stringify(assignment.value) + ")"

    # Describes a function declaration with parameters, return type, and body
    def visit_function(self, function_):
        string = "Function with parameters: ("
        for i in function_.parameters:
            # Print each parameter name
            string += i.lexeme + ", "
        string += "), return value: " + self.stringify(function_.value) + ", body: [\n"
        self.indent += 1
        for i in function_.body:
            # Pretty print each line of the function body
            string += "\t" * self.indent + self.stringify(i) + "\n"
        self.indent -= 1
        string += "\t" * self.indent + "]"
        return string

    # Represents a binary operator like +, -, *, / in prefix notation
    def visit_binary_operator(self, binary_operator):
        # Use prefix style to avoid ambiguity and match internal representation
        return binary_operator.operator.lexeme + "(" + self.stringify(binary_operator.left) + ", " + self.stringify(binary_operator.right) + ")"

    # Represents a unary operator like -x or !x in prefix form
    def visit_unary_operator(self, unary_operator):
        return unary_operator.operator.lexeme + "(" + self.stringify(unary_operator.expression) + ")"

    # Represents accessing a field of a charter object (e.g., obj.field)
    def visit_doctrine_call(self, doctrine_call):
        return "Doctrine call with parent: " + self.stringify(doctrine_call.parent) + ", child: " + doctrine_call.child.lexeme

    # Represents a function call with arguments
    def visit_function_call(self, function_call):
        string = "Function call with variable: " + self.stringify(function_call.variable) + ", arguments: ("
        for i in function_call.arguments:
            string += self.stringify(i)
        string += ")"
        return string

    # Represents accessing an array element at a given index
    def visit_array_call(self, array_call):
        return "Array call with variable: " + self.stringify(array_call.variable) + ", address: " + self.stringify(array_call.address)

    # Represents a reference to a named variable
    def visit_variable(self, variable):
        return "(Variable : " + variable.identifier.lexeme + ")"
    
    # Represents creates a doctrine
    def visit_doctrine(self, doctrine):
        string = "(Doctrine with prototype : " + self.stringify(doctrine.prototype) + ")"
        return string

    # Handles literal values like numbers, strings, booleans
    def visit_literal(self, literal):
        return str(literal.value)

    # Represents a grouped subexpression with parentheses
    def visit_grouping(self, grouping):
        return "Grouping (" + self.stringify(grouping.expression) + ")"
    
    # Represents a print statement
    def visit_output(self, output):
        return ""

    # Generic method to dispatch the node to its corresponding visitor
    def stringify(self, node):
        # This calls the accept method on the node, which will call the correct visitor method above
        return node.accept(self)
