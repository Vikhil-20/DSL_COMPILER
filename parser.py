class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, token_type):
        token = self.current()
        if token and token[0] == token_type:
            self.pos += 1
            return token[1]
        raise SyntaxError(f"Expected {token_type}, got {token}")

    def parse(self):
        stmts = []
        while self.current():
            if self.current()[0] == 'PRINT':
                stmts.append(self.parse_print())
            elif self.current()[0] == 'IF':
                stmts.append(self.parse_if())
            else:
                stmts.append(self.parse_assign())
        return stmts

    def parse_assign(self):
        left = self.eat('ID')
        self.eat('EQUAL')

        if self.current()[0] == 'LBRACKET':
            val = self.parse_matrix()
            return ('assign_matrix', left, val)

        op1 = self.eat('ID')
        op = self.current()[1]
        self.pos += 1
        op2 = self.eat('ID')

        return ('assign_op', left, op1, op, op2)

    def parse_matrix(self):
        matrix = []
        self.eat('LBRACKET')
        while True:
            self.eat('LBRACKET')
            row = []
            while True:
                row.append(int(self.eat('NUMBER')))
                if self.current()[0] == 'COMMA':
                    self.eat('COMMA')
                else:
                    break
            self.eat('RBRACKET')
            matrix.append(row)
            if self.current()[0] == 'COMMA':
                self.eat('COMMA')
            else:
                break
        self.eat('RBRACKET')
        return matrix

    def parse_print(self):
        self.eat('PRINT')
        name = self.eat('ID')
        return ('print', name)

    def parse_if(self):
        self.eat('IF')
        self.eat('ID')  # det
        self.eat('LPAREN')
        var = self.eat('ID')
        self.eat('RPAREN')
        self.eat('GT')
        val = int(self.eat('NUMBER'))
        self.eat('COLON')
        stmt = self.parse_print()
        return ('if', var, val, stmt)