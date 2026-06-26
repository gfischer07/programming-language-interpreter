# The base class of the ast node
class AST_node():
    # The accept function that each AST node will have
    def accept(self, visitor):
        pass


# Program node
class AST_program(AST_node):
    # Initialise the children attributes
    def __init__(self, statements):
        self.statements = statements
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_program(self)


# Charter node
class AST_charter(AST_node):
    # Initialise the children attributes
    def __init__(self, doctrine, declarations, token):
        self.doctrine = doctrine
        self.declarations = declarations
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_charter(self)


# Variable declaration node
class AST_decree(AST_node):
    # Initialise the children attributes
    def __init__(self, seal, identifier, initialiser):
        self.seal = seal
        self.identifier = identifier
        self.initialiser = initialiser
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_decree(self)


# Array node
class AST_array(AST_node):
    # Initialise the children attributes
    def __init__(self, size, token):
        self.size = size
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_array(self)


# Block node
class AST_block(AST_node):
    # Initialise the children attributes
    def __init__(self, statements):
        self.statements = statements
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_block(self)


# While node
class AST_while(AST_node):
    # Initialise the children attributes
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_while(self)


# Return node
class AST_return(AST_node):
    # Initialise the children attributes
    def __init__(self, token):
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_return(self)


# If node
class AST_if(AST_node):
    # Initialise the children attributes
    def __init__(self, condition, if_branch, else_branch):
        self.condition = condition
        self.if_branch = if_branch
        self.else_branch = else_branch
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_if(self)


# Switch node
class AST_switch(AST_node):
    # Initialise the children attributes
    def __init__(self, value, cases, default):
        self.value = value
        self.cases = cases
        self.default = default
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_switch(self)


# Case node
class AST_case(AST_node):
    # Initialise the children attributes
    def __init__(self, value, body):
        self.value = value
        self.body = body
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_case(self)


# Assignment node
class AST_assignment(AST_node):
    # Initialise the children attributes
    def __init__(self, variable, value):
        self.variable = variable
        self.value = value
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_assignment(self)


# Function node
class AST_function(AST_node):
    # Initialise the children attributes
    def __init__(self, parameters, body, value):
        self.parameters = parameters
        self.body = body
        self.value = value
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_function(self)

# Doctrine node
class AST_doctrine(AST_node):
    # Initialise the children attributes
    def __init__(self, prototype):
        self.prototype = prototype
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_doctrine(self)


# Binary operator node
class AST_binary_operator(AST_node):
    # Initialise the children attributes
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_binary_operator(self)


# Unary operator node
class AST_unary_operator(AST_node):
    # Initialise the children attributes
    def __init__(self, operator, expression):
        self.operator = operator
        self.expression = expression
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_unary_operator(self)


# Doctrine call node
class AST_doctrine_call(AST_node):
    # Initialise the children attributes
    def __init__(self, parent, child, token):
        self.parent = parent
        self.child = child
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_doctrine_call(self)


# Function call node
class AST_function_call(AST_node):
    # Initialise the children attributes
    def __init__(self, variable, arguments, token):
        self.variable = variable
        self.arguments = arguments
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_function_call(self)


# Array call node
class AST_array_call(AST_node):
    # Initialise the children attributes
    def __init__(self, variable, address, token):
        self.variable = variable
        self.address = address
        self.token = token
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_array_call(self)


# Variable node
class AST_variable(AST_node):
    # Initialise the children attributes
    def __init__(self, identifier):
        self.identifier = identifier
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_variable(self)

# Literal node
class AST_literal(AST_node):
    # Initialise the children attributes
    def __init__(self, value):
        self.value = value
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_literal(self)


# Grouping node
class AST_grouping(AST_node):
    # Initialise the children attributes
    def __init__(self, expression):
        self.expression = expression
    
    # Visitor pattern
    def accept(self, visitor):
        return visitor.visit_grouping(self)

# Output node
class AST_output(AST_node):
    # Initialise the children attributes
    def __init__(self, expression):
        self.expression = expression
    
    # Visitor pattern
    def accept(self, visitor):
        visitor.visit_output(self)