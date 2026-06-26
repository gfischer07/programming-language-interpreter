# Importing the token file to create tokens
from token_classes import TokenType, Token
# Importing the error classes to return errors
from exception_classes import SyntaxError

# The scanner class
class Scanner():
    def __init__(self):     
        # Define the scanner's attributes
        self.tokens = []
        self.source = ""
        self.current = 0
        self.start = 0
        self.line = 1
    
    # Method for scanning the raw source code
    def scan(self, source):
        self.source = source # set the source attribute
        self.tokens = [] # clear the tokens list
        self.current = 0 # set the current character to 0
        self.line = 1 # set the current line to 1 - the reason this is kept track of is for error messages
        
        # Loop through the source while not at the end
        while not self.end_of_source():
            self.start = self.current # set the start of the current token
            char = self.advance() # advance through the source
            match char:
                # Arithmetic operator tokens
                case "+":
                    self.add_token(TokenType.PLUS)
                case "-":
                    self.add_token(TokenType.MINUS)
                case "*":
                    self.add_token(TokenType.STAR)
                # An arithmetic operator that may also be part of a comment
                case "/":
                    if self.consume("/"): # this handles single line comments
                        while self.advance() != "\n": pass # keep advancing until a newline character is found
                        self.line += 1 # increment the line counter
                    elif self.consume("{"): # this handles multi-line comments
                        char = self.advance()
                        while not (char == "}" and self.peek() == "/"):
                            if self.end_of_source(): 
                                raise SyntaxError("Unclosed comment.", self.line)
                            char = self.advance()
                    else: # this handles the arithmetic operator
                        self.add_token(TokenType.SLASH)

                # Logical operator tokens
                case "&":
                    self.add_token(TokenType.AND) 
                case "|":
                    self.add_token(TokenType.PIPE)
                case "!":
                    self.add_token(TokenType.NOT)

                # Assignment and equality operators
                case "=":
                    if self.consume("="): self.add_token(TokenType.ASSIGN) # check if the token lexeme is "==" or "="
                    else: self.add_token(TokenType.EQUAL)
                case "<":
                    if self.consume("="): self.add_token(TokenType.LESS_EQUAL) # check if the token lexeme is "<=" or "<"
                    else: self.add_token(TokenType.LESS)
                case ">":
                    if self.consume("="): self.add_token(TokenType.GREATER_EQUAL) # check if the token lexeme is ">=", ">>" or ">"
                    elif self.consume(">"): self.add_token(TokenType.ARROW)
                    else: self.add_token(TokenType.GREATER)

                # Different type of parenthesis
                case "(":
                    self.add_token(TokenType.LPAREN)
                case ")":
                    self.add_token(TokenType.RPAREN)
                case "{":
                    self.add_token(TokenType.LBRACE)
                case "}":
                    self.add_token(TokenType.RBRACE)
                case "[":
                    self.add_token(TokenType.LBRACKET)
                case "]":
                    self.add_token(TokenType.RBRACKET)
                
                # Other single character tokens
                case ",":
                    self.add_token(TokenType.COMMA)
                case ":":
                    self.add_token(TokenType.COLON)
                case ";":
                    self.add_token(TokenType.SEMICOLON)
                case ".":
                    self.add_token(TokenType.DOT)
                case "~":
                    self.add_token(TokenType.TILDE)
                
                # Ignoring comments and whitespace
                case "\n":
                    self.line += 1 # add one to the current line variable
                case " " | "\t":
                    pass # ignore whitespace
                # Comments
                case "#":
                    while self.advance() != "\n": pass # keep advancing until a newline character is found
                    self.line += 1 # increment the line counter by one


                # String tokens
                case "\"":
                    # Repeatedly advance through the string until a quotation mark or the end of the source
                    while not (self.end_of_source() or self.peek() == "\""):
                        if self.advance()=="\n": line += 1 # if a newline is found update the line counter
                    if self.consume("\""):
                        # Add a token for the string using the value found between the two quation marks in the lexeme
                        self.add_token(TokenType.STRING, self.source[self.start + 1 : self.current - 1])
                    else:
                        # Raise an error if the string has no closing quotation marks
                        raise SyntaxError("String with no closing quotation marks.", self.line)
                
                # Other types of token
                case _:
                    # If the character is a digit add a numer token
                    if char.isdigit():
                        # While the current character is a digit advance
                        while not self.end_of_source() and self.peek().isdigit():
                            self.advance()
                        # If the next character is a . advance and start looping through digits again
                        if self.consume("."):
                            # While the current character is a digit advance
                            while not self.end_of_source() and self.peek().isdigit():
                                self.advance()
                        # Add a number token using the float of the lexeme of the token
                        self.add_token(TokenType.NUMBER, float(self.source[self.start:self.current]))
                    # If the character is an alphabetic character add a keyword or identifier
                    elif char.isalpha():
                        next_char = self.peek()
                        # While the next character is alphanumeric or an underscore advance
                        while not self.end_of_source() and (next_char.isalnum() or next_char=="_"):
                            self.advance()
                            next_char = self.peek()
                        # Then try to match the keyword
                        self.match_keyword(self.source[self.start:self.current])
                    else:
                        # Raise an error if the character doesn't match any of the conditions above
                        raise SyntaxError("Invalid character.", self.line)
            
        # Finally add an end of file token so the parser knows when the file ends
        self.start = self.current
        self.add_token(TokenType.EOF)

        return self.tokens # return the list of tokens
    
    # Function that returns the current characters and advances through the source
    def advance(self):
        self.current += 1
        return self.source[self.current - 1]
    
    # Function that adds a token to the token list which takes an optional value parameter which is None by default
    def add_token(self, type, value=None):
        lexeme = self.source[self.start:self.current] # get the lexeme by slicing the string using the start and current pointers
        new_token = Token(lexeme, type, self.line, value) # create a new instance of the token class using the given attributes
        self.tokens.append(new_token) # append that token object to the list of tokens
    
    # Function that takes a character and advances and returns true if its found and returns false otherwise
    def consume(self, value):
        if self.end_of_source():
            return False
        elif self.source[self.current]==value: 
            self.advance()
            return True
        else: 
            return False
    
    # Function that returns the character at the current pointer without advancing
    def peek(self):
        if self.end_of_source(): return None
        return self.source[self.current]
    
    # Function that compares an input with every possible keyword adding the corresponding token or adding an identifier if none match
    def match_keyword(self, keyword):
        match keyword:
            case "true":
                self.add_token(TokenType.BOOLEAN, True)
            case "false":
                self.add_token(TokenType.BOOLEAN, False)
            case "void":
                self.add_token(TokenType.VOID, None)
            case "if":
                self.add_token(TokenType.IF)
            case "else":
                self.add_token(TokenType.ELSE)
            case "while":
                self.add_token(TokenType.WHILE)
            case "return":
                self.add_token(TokenType.RETURN)
            case "decree":
                self.add_token(TokenType.DECREE)
            case "seal":
                self.add_token(TokenType.SEAL)
            case "charter":
                self.add_token(TokenType.CHARTER)
            case "and":
                self.add_token(TokenType.AND)
            case "or":
                self.add_token(TokenType.OR)
            case "not":
                self.add_token(TokenType.NOT)
            case "switch":
                self.add_token(TokenType.SWITCH)
            case "case":
                self.add_token(TokenType.CASE)
            case "output":
                self.add_token(TokenType.OUTPUT)
            case "input":
                self.add_token(TokenType.INPUT)
            case "default":
                self.add_token(TokenType.DEFAULT)
            case _:
                self.add_token(TokenType.IDENTIFIER)
                
    # Function that checks if the current pointer has reached the end of the source or not returning true if it is and false if it isn't
    def end_of_source(self):
        if self.current >= len(self.source):
            return True
        else:
            return False