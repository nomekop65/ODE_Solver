from tokens import token, TokenType


def tokenize(input_string):
    tokenlist= []
    eq=input_string
    i=0
    n= len(eq)

    while i<n:
        c= eq[i]
        if c.isspace():
            i+=1
            continue
        elif c=="(":
            tokenlist.append(token(TokenType.LPAREN, c, i, i+1))
            i+=1
        elif c==")":
            tokenlist.append(token(TokenType.RPAREN, c, i, i+1))
            i+=1
        elif c =="=":
            tokenlist.append(token(TokenType.EQUAL, c, i, i+1))
            i+=1
        elif c in "+-*/^":
            tokenlist.append(token(TokenType.OP, c, i, i+1))
            i+=1
        elif c.isdigit() or (c=='.' and i+1<n and eq[i+1].isdigit()):
            start= i
            has_dot= False
            while i<n and (eq[i].isdigit() or eq[i]=='.'):
                if eq[i]=='.':
                    if has_dot:
                        raise ValueError(f"Invalid number with multiple dots at position {i}")
                    has_dot= True
                i+=1
            tokenlist.append(token(TokenType.NUMBER, eq[start:i], start, i))
        elif c.isalpha():
            start= i
            while i<n and (eq[i].isalpha() or eq[i].isdigit() or eq[i]=="_"):
                i+=1
            tokenlist.append(token(TokenType.NAME, eq[start:i], start, i))

        else:
            raise ValueError(f"Unexpected character '{c}' at position {i}")
        
    tokenlist.append(token(TokenType.EOF, "", n, n))
    return tokenlist