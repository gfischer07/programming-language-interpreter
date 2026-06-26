# Imports
from enum import Enum, auto

# The token type class
class TokenType(Enum):
    # End of file
    EOF = auto()

    # Identifiers and literals
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()
    BOOLEAN = auto()
    VOID = auto()

    # Keywords
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    RETURN = auto()
    SEAL = auto()
    DECREE = auto()   # My declaration keyword
    CHARTER = auto()  # My object type
    SWITCH = auto()
    CASE = auto()
    INPUT = auto()
    OUTPUT = auto()
    DEFAULT = auto()

    # Operators
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    ASSIGN = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()
    LESS = auto()
    LESS_EQUAL = auto()
    GREATER = auto()
    GREATER_EQUAL = auto()
    AND = auto()
    OR = auto()
    NOT = auto()

    # Delimiters and symbols
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    COMMA = auto()
    COLON = auto()
    SEMICOLON = auto()
    DOT = auto()
    ARROW = auto()  # ">>" for functions
    TILDE = auto()
    PIPE = auto()

class Token():
    # Inititaliser that sets to token attributes
    def __init__(self, lexeme, type, line, value):
        self.lexeme = lexeme
        self.type = type
        self.line = line
        self.value = value
    
    # Function that sets what an instance of the class returns when changed to a string
    def __str__(self):
        return str([self.lexeme, self.type.name, self.line, self.value])