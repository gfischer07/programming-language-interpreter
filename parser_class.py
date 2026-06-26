# Importing the error classes to return errors
from exception_classes import SyntaxError
from AST_node_classes import *
from token_classes import TokenType

# The parser class
class Parser():
    def __init__(self):
        # Define the parsers attributes for constistency so that they are all in one place
        self.tokens = []
        self.ast = None
        self.current = 0

    # Define the parse function which takes a list of tokens as an input and outputs an AST
    def parse(self, tokens):
        self.tokens = tokens
        self.current = 0
        return self.program()
    
    # Create a program AST node and return it
    def program(self):
        statements = []
        while not self.end_of_file():
            statements.append(self.declaration(False)) # repeatedly appends declarations to the list
        return AST_program(statements)
    
    # Determine which type of the declaration AST node and return it
    def declaration(self, charter_body):
        if self.match(TokenType.CHARTER): # if the token is a charter keyword run the charter method
            return self.charter()
        elif self.match(TokenType.SEAL): # if the token is a seal or decree keyword run the decree method
            return self.decree(True)
        elif self.match(TokenType.DECREE): # (the argument for the decree method lets the method know whether the variable is a constant)
            return self.decree(False)
        elif not charter_body:
            return self.statement() # since there is no declaration token return a different kind of statement
        else: # if chater_body is true report an errror
            self.report("Only declaration statements allowed within charter body.")

    # Create a charter AST node and return it
    def charter(self):
        # Consume the expected doctrine and left brace tokens
        doctrine = self.expression()
        self.consume(TokenType.LBRACE, "Charter declaration must have a body.")
        token = self.previous()
        # Create a list of the declarations within the charter
        declarations = []
        while not self.peek(TokenType.RBRACE) and not self.end_of_file():
            declarations.append(self.declaration(True)) # the true argument lets the declaration method know this is a charter body
        # If there isn't a closing brace report an error
        self.consume(TokenType.RBRACE, "Unclosed charter body.")
        # Create and return the AST node
        return AST_charter(doctrine, declarations, token)

    # Create a decree AST node and return it
    def decree(self, seal):
        # Determine whether the variable is a constant or not
        constant = False
        if seal:
            self.consume(TokenType.DECREE, "Expected decree keyword after seal.")
            constant = True
        # Consume the expected identifier
        identifier = self.consume(TokenType.IDENTIFIER, "Variable declaration must have an identifier.")
        # Set the initialiser if there is one
        initialiser = None
        if self.match(TokenType.ASSIGN):
            initialiser = self.expression()
        # Consume the expected semicolon
        self.consume(TokenType.SEMICOLON, "Expected semicolon after decree.")
        # Create and return the AST node
        return AST_decree(constant, identifier, initialiser)

    # Determine which type of statement is written and return it
    def statement(self):
        if self.match(TokenType.LBRACE): # check for a left brace token indicating a block
            return self.block()
        elif self.match(TokenType.WHILE): # check for a while token indicating a while statement
            return self.while_() # (some keywords have an underscore after to prevent conflicting with the python keywords)
        elif self.match(TokenType.IF): # check for an if token indicating an if statement
            return self.if_()
        elif self.match(TokenType.RETURN): # check for a return token indicating a return statement
            return self.return_()
        elif self.match(TokenType.SWITCH): # check for a switch token indicating a switch statement
            return self.switch()
        elif self.match(TokenType.OUTPUT): # check for a print token indicating a print statement
            return self.output()
        else: # if none of the others are met there must be an expression statement (an expression being called as a statement)
            expression_statement = self.expression()
            self.consume(TokenType.SEMICOLON, "Expected semicolon after expression.") # this expression statement must have a semicolon
            return expression_statement

    # Create and return an output AST node
    def output(self):
        expression = self.expression()
        self.consume(TokenType.SEMICOLON, "Expected semicolon after output statement.")
        return AST_output(expression)

    # Create and return a block AST node
    def block(self):
        # Create a list of statements inside of the block
        statements = []
        while not self.peek(TokenType.RBRACE) and not self.end_of_file():
            statements.append(self.declaration(False)) # the false argument lets the declaration method know this is not a charter body
        # If there isn't a closing brace report an error
        self.consume(TokenType.RBRACE, "Unclosed block.")
        # Create and return the AST node
        return AST_block(statements)

    # Create and return a while AST node
    def while_(self):
        self.consume(TokenType.LPAREN, "Expected left parenthesis before while statement condition.")
        condition = self.expression() # get the condition of the while statement
        self.consume(TokenType.RPAREN, "Expected right parenthesis after while statement condition.")
        body = self.statement() # get the body of the while statement
        return AST_while(condition, body)
    
    # Create and return an if AST node
    def if_(self):
        self.consume(TokenType.LPAREN, "Expected left parenthesis before if statement condition.")
        condition = self.expression() # get the condition of the if statement
        self.consume(TokenType.RPAREN, "Expected right parenthesis after if statement condition.")
        if_branch = self.statement() # get the if branch of the if statement
        else_branch = None
        if self.match(TokenType.ELSE): # get the else branch of the if statement only if there is an else token
            else_branch = self.statement()
        return AST_if(condition, if_branch, else_branch)
    
    # Create and return a return AST node
    def return_(self):
        self.consume(TokenType.SEMICOLON, "Expected semicolon after return statement")
        return AST_return(self.previous())

    # Create and return a switch AST node
    def switch(self):
        self.consume(TokenType.LPAREN, "Expected left parenthesis before switch statement variable.")
        variable = self.expression() # get the variable of the switch statement
        self.consume(TokenType.RPAREN, "Expected right parenthesis after switch statement variable.")
        self.consume(TokenType.LBRACE, "Switch statement must have a body.")
        # Create a list of token cases
        cases = []
        while self.match(TokenType.CASE) and not self.end_of_file():
            cases.append(self.case())
        # Take a default case if there is one
        default = None
        if self.match(TokenType.DEFAULT):
            self.consume(TokenType.COLON, "Expected colon before default case body")
            default = self.statement()
        self.consume(TokenType.RBRACE, "Expected right brace here to close switch statement.")
        # Create and return the AST node
        return AST_switch(variable, cases, default)
    
    # Create and return a case AST node
    def case(self):
        value = self.expression() # get the value of the case
        self.consume(TokenType.COLON, "Expected colon before case body")
        body = self.statement() # get the body of the case
        return AST_case(value, body)
    
    # Create and return an expression AST node
    def expression(self):
        # if self.match(TokenType.PIPE): # check for a pipe token indicating a function
        #     return self.function_()
        # elif self.match(TokenType.LBRACKET): # check for a left bracket token indicating an array
        #     return self.array()
        # elif self.match(TokenType.TILDE): # check for a tilde indicating a doctrine
        #     return self.doctrine()
        # else:
            return self.assignment() # test
    
    # Create and return a function AST node
    def function_(self):
        # Create a list of identifiers for the parameters
        parameters = []
        if self.peek(TokenType.IDENTIFIER):
            parameters.append(self.consume(TokenType.IDENTIFIER, "Expected identifier."))
            while self.match(TokenType.COMMA) and not self.end_of_file():
                parameters.append(self.consume(TokenType.IDENTIFIER, "Expected identifier as argument."))
        self.consume(TokenType.PIPE, "Unclosed set of arguments.")
        self.consume(TokenType.ARROW, "Expected arrow to lead to function body after parameters.")
        self.consume(TokenType.LBRACKET, "Function must have a body.")
        # Create a list of declarations for the function body
        body = []
        while not self.peek(TokenType.RBRACKET) and not self.end_of_file():
            body.append(self.declaration(False)) # the false argument lets the declaration method know this is not a charter body
        self.consume(TokenType.RBRACKET, "Unclosed function body.")
        self.consume(TokenType.ARROW, "Expected arrow to lead to function return value after body.")
        # Find out the return value of the function
        self.consume(TokenType.LPAREN, "Expected left parenthesis before function value.")
        value = self.expression()
        self.consume(TokenType.RPAREN, "Expected right parenthesis after function value.")
        # Create and return the AST node
        return AST_function(parameters, body, value)
    
    # Create and return an array AST node
    def array(self):
        token = self.previous()
        size = self.expression() # find out the size of the array
        self.consume(TokenType.RBRACKET, "Expected right bracket after array size.")
        return AST_array(size, token)
    
    # Create and return a doctrine AST node
    def doctrine(self):
        prototype = self.expression() # find out the prototype
        self.consume(TokenType.TILDE, "Expected tilde after doctrine prototype.")
        return AST_doctrine(prototype)
    
    # Create and return an assignment AST node (if there is one otherwise return the output of or_)
    def assignment(self):
        variable = self.or_() # get the potential assignment target
        if self.match(TokenType.ASSIGN): 
            # If there is an assign token make sure the assignment target is of valid type and then return an AST assignment node
            valid_types = (AST_variable, AST_doctrine_call, AST_array_call)
            if type(variable) in valid_types:
                value = self.expression()
                return AST_assignment(variable, value)
            # Otherwise report an error
            self.report("Invalid assignment target.")
        else:
            # If there is no assignment just return the expression of lower precedence
            return variable

    # Create and return an or binary AST node (if there is one otherwise return the output of and_)
    def or_(self):
        expression = self.and_() # get the left branch of the potential or expression
        while self.match(TokenType.OR, TokenType.PIPE): # while there is an or token keep creating binary operator nodes
            operator = self.previous()
            right = self.and_()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression

    # Create and return an and binary AST node (if there is one otherwise return the output of equality)
    def and_(self):
        expression = self.equality() # get the left branch of the potential and expression
        while self.match(TokenType.AND): # while there is an and token keep creating binary operator nodes
            operator = self.previous()
            right = self.equality()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression
    
    # Create and return an equality binary AST node (if there is one otherwise return the output of comparison)
    def equality(self):
        expression = self.comparison() # get the left branch of the potential equality expression
        while self.match(TokenType.EQUAL): # while there is an equals token keep creating binary operator nodes
            operator = self.previous()
            right = self.comparison()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression

    # Create and return a comparison binary AST node (if there is one otherwise return the output of term)
    def comparison(self):
        expression = self.term() # get the left branch of the potential comparison expression
        # While one of the comparison tokens is matched, keep creating binary operator nodes
        while self.match(TokenType.GREATER, TokenType.GREATER_EQUAL, TokenType.LESS, TokenType.LESS_EQUAL):
            operator = self.previous()
            right = self.term()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression
    
    # Create and return a term binary AST node (if there is one otherwise return the output of factor)
    def term(self):
        expression = self.factor() # get the left branch of the potential term expression
        # While one of the minus or plus tokens is matched, keep creating binary operator nodes
        while self.match(TokenType.MINUS, TokenType.PLUS):
            operator = self.previous()
            right = self.factor()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression
    
    # Create and return a factor binary AST node (if there is one otherwise return the output of unary)
    def factor(self):
        expression = self.unary() # get the left branch of the potential factor expression
        # While one of the slash or star tokens is matched, keep creating binary operator nodes
        while self.match(TokenType.SLASH, TokenType.STAR):
            operator = self.previous()
            right = self.unary()
            expression = AST_binary_operator(expression, operator, right)
        return expression # finally return the created expression
    
    # Create and return a unary expression AST node (if there is one otherwise return the output of call)
    def unary(self):
        # If there is a bang or minus token, create a unary operator node
        if self.match(TokenType.NOT, TokenType.MINUS):
            operator = self.previous()
            expression = self.unary()
            return AST_unary_operator(operator, expression) # return the created unary operator node

        return self.call() # otherwise, return the result of calling the next expression type
    
    # Create and return a call expression AST node (if there is one, otherwise return the output of primary)
    def call(self):
        expression = self.primary() # test
        # if self.peek(TokenType.IDENTIFIER):
        #     # If the next token is an identifier, treat it as an AST_variable
        #     identifier = self.consume(TokenType.IDENTIFIER, "Expect identifier.")
        #     expression = AST_variable(identifier)  # Make it an AST_variable if it's an identifier
        # else:
        #     # Otherwise, process the primary expression (e.g., literals, parenthesized expressions)
        #     return self.primary()

        # Handle any calls
        while self.peek(TokenType.LPAREN, TokenType.DOT, TokenType.LBRACKET):
            # If the next token is an opening parenthesis, it's a function call
            if self.match(TokenType.LPAREN):
                token = self.previous()
                arguments = []
                # Iteratively add arguments to the list
                while not self.peek(TokenType.RPAREN) and not self.end_of_file():
                    arguments.append(self.expression())
                    if self.peek(TokenType.RPAREN):
                        break
                    self.consume(TokenType.COMMA, "Expected comma between arguments.")
                self.consume(TokenType.RPAREN, "Unclosed arguments for function call.")
                expression = AST_function_call(expression, arguments, token)  # return a function call AST node
            
            # If the next token is a dot, it's a doctrine call
            elif self.match(TokenType.DOT):
                token = self.previous()
                identifier = self.consume(TokenType.IDENTIFIER, "Expect identifier after dot.")  # get the field name
                expression = AST_doctrine_call(expression, identifier, token)  # return a doctrine call AST node
            
            # If the next token is a left square bracket, it's an array index access
            elif self.match(TokenType.LBRACKET):
                token = self.previous()
                index = self.expression()  # parse the expression inside the bracket (array index)
                self.consume(TokenType.RBRACKET, "Expect right bracket after array index.")  # expect closing bracket
                expression = AST_array_call(expression, index, token)  # return an array call AST node
        
        return expression  # finally return the created expression
    
    def primary(self):
        # If the token is any literal add a literal node
        if self.match(TokenType.BOOLEAN, TokenType.STRING, TokenType.NUMBER, TokenType.VOID):
            return AST_literal(self.previous().value)
        # If the token is a grouping add a grouping node
        elif self.match(TokenType.LPAREN):
            expression = self.expression()
            self.consume(TokenType.RPAREN, "Expected right parenthesis after expression.")
            return AST_grouping(expression)
        # Test
        elif self.match(TokenType.IDENTIFIER):
            return AST_variable(self.previous())
        elif self.match(TokenType.PIPE): # check for a pipe token indicating a function
            return self.function_()
        elif self.match(TokenType.LBRACKET): # check for a left bracket token indicating an array
            return self.array()
        elif self.match(TokenType.TILDE): # check for a tilde indicating a doctrine
            return self.doctrine()
        # Otherwise there is a missing expression and an error should be reported
        else:
            self.report("Expected expression.")

    # Check if the end of the file has been reached
    def end_of_file(self):
        if self.tokens[self.current].type == TokenType.EOF: return True
        else: return False
    
    # Advance if the current token matches any input and return true, otherwise return false
    def match(self, *tokens):
        if self.tokens[self.current].type in tokens:
            self.current += 1
            return True
        else:
            return False
    
    # Used for checking the current token without advancing
    def peek(self, *tokens):
        if self.tokens[self.current].type in tokens:
            return True
        else:
            return False
    
    # Advance if the current token matches the input and raise an error otherwise.
    def consume(self, token, message):
        current_token = self.tokens[self.current]
        if current_token.type == token:
            self.current += 1
            return current_token
        else:
            self.report(message)
    
    # Get the previous token
    def previous(self):
        return self.tokens[self.current - 1]
        
    # Method for reporting errors
    def report(self, message):
        line = self.tokens[self.current].line
        raise SyntaxError(message, line)