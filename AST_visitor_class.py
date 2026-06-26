from abc import ABC, abstractmethod

# The abstract visitor class for AST nodes
# This class defines abstract methods for visiting each type of AST node.
# Concrete visitor classes should implement these methods to handle specific node types.
class AST_visitor(ABC):
    # Abstract method for visiting a program node
    # The 'program' argument represents the AST node for a program.
    @abstractmethod
    def visit_program(self, program):
        pass

    # Abstract method for visiting a charter node
    # The 'charter' argument represents the AST node for a charter.
    @abstractmethod
    def visit_charter(self, charter):
        pass
    
    # Abstract method for visiting a variable declaration node
    # The 'variable_declaration' argument represents the AST node for a variable declaration.
    @abstractmethod
    def visit_decree(self, variable_declaration):
        pass

    # Abstract method for visiting an array node
    # The 'array' argument represents the AST node for an array.
    @abstractmethod
    def visit_array(self, array):
        pass
    
    # Abstract method for visiting a block node
    # The 'block' argument represents the AST node for a block (a group of statements).
    @abstractmethod
    def visit_block(self, block):
        pass
    
    # Abstract method for visiting a while loop node
    # The '_while' argument represents the AST node for a while loop.
    @abstractmethod
    def visit_while(self, _while):
        pass
    
    # Abstract method for visiting a return statement node
    # The '_return' argument represents the AST node for a return statement.
    @abstractmethod
    def visit_return(self, _return):
        pass
    
    # Abstract method for visiting an if statement node
    # The '_if' argument represents the AST node for an if statement.
    @abstractmethod
    def visit_if(self, _if):
        pass
    
    # Abstract method for visiting a switch statement node
    # The 'switch' argument represents the AST node for a switch statement.
    @abstractmethod
    def visit_switch(self, switch):
        pass
    
    # Abstract method for visiting a case node
    # The 'case' argument represents the AST node for a case in a switch statement.
    @abstractmethod
    def visit_case(self, case):
        pass
    
    # Abstract method for visiting an assignment node
    # The 'assignment' argument represents the AST node for a variable assignment.
    @abstractmethod
    def visit_assignment(self, assignment):
        pass
    
    # Abstract method for visiting a function node
    # The 'function' argument represents the AST node for a function
    @abstractmethod
    def visit_function(self, function):
        pass
    
    # Abstract method for visiting a binary operator node
    # The 'binary_operator' argument represents the AST node for a binary operation (e.g., addition, multiplication).
    @abstractmethod
    def visit_binary_operator(self, binary_operator):
        pass
    
    # Abstract method for visiting a unary operator node
    # The 'unary_operator' argument represents the AST node for a unary operation (e.g., negation, logical NOT).
    @abstractmethod
    def visit_unary_operator(self, unary_operator):
        pass
    
    # Abstract method for visiting a doctrine call node
    # The 'doctrine_call' argument represents the AST node for calling a doctrine (e.g., invoking a class or structure).
    @abstractmethod
    def visit_doctrine_call(self, doctrine_call):
        pass
    
    # Abstract method for visiting a doctrine node
    # The 'doctrine' argument represents the AST node for a doctrine.
    @abstractmethod
    def visit_doctrine(self, doctrine):
        pass

    # Abstract method for visiting a function call node
    # The 'function_call' argument represents the AST node for calling a function.
    @abstractmethod
    def visit_function_call(self, function_call):
        pass
    
    # Abstract method for visiting an array call node
    # The 'array_call' argument represents the AST node for accessing an array element.
    @abstractmethod
    def visit_array_call(self, array_call):
        pass
    
    # Abstract method for visiting a variable node
    # The 'variable' argument represents the AST node for a variable reference.
    @abstractmethod
    def visit_variable(self, variable):
        pass
    
    # Abstract method for visiting a literal value node
    # The 'literal' argument represents the AST node for a literal (constant) value (e.g., number, string).
    @abstractmethod
    def visit_literal(self, literal):
        pass
    
    # Abstract method for visiting a grouping node
    # The 'grouping' argument represents the AST node for a grouping of expressions (e.g., parentheses).
    @abstractmethod
    def visit_grouping(self, grouping):
        pass

    # Abstract method for visiting a output statement node
    # The 'output' argument represents the AST node for a output statement.
    @abstractmethod
    def visit_output(self, output):
        pass
