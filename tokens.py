from enum import Enum, auto
from dataclasses import dataclass





@dataclass
class token:
    type: TokenType
    lexme: str
    start: int
    end: int
    
class TokenType(Enum):
    NUMBER = auto()
    NAME = auto()
    OP=auto()
    LPAREN=auto()
    RPAREN=auto()
    EQUAL=auto()
    EOF=auto()