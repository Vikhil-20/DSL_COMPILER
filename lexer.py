import re

TOKEN_TYPES = [
    ('NUMBER', r'\d+'),
    ('PRINT', r'print'),
    ('IF', r'if'),
    ('ID', r'[A-Za-z_][A-Za-z0-9_]*'),
    ('PLUS', r'\+'),
    ('MINUS', r'-'),
    ('MUL', r'\*'),
    ('EQUAL', r'='),
    ('LBRACKET', r'\['),
    ('RBRACKET', r'\]'),
    ('COMMA', r','),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('COLON', r':'),
    ('GT', r'>'),
    ('SKIP', r'[ \t\n]+'),
]

def tokenize(code):
    tokens = []
    while code:
        match = None
        for ttype, pattern in TOKEN_TYPES:
            regex = re.compile(pattern)
            match = regex.match(code)
            if match:
                text = match.group(0)
                if ttype != 'SKIP':
                    tokens.append((ttype, text))
                code = code[len(text):]
                break
        if not match:
            raise SyntaxError(f"Invalid character: {code[0]}")
    return tokens