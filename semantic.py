class SemanticAnalyzer:
    def __init__(self, symbol_table):
        self.symbol_table = symbol_table

    def check(self, node):

        # MATRIX ASSIGNMENT
        if node[0] == 'assign_matrix':
            _, name, value = node
            self.symbol_table.insert(name, value)

        # OPERATION CHECK
        elif node[0] == 'assign_op':
            _, target, A, op, B = node

            A_val = self.symbol_table.lookup(A)
            B_val = self.symbol_table.lookup(B)

            # DIMENSION CHECK
            if op == '+':
                if len(A_val) != len(B_val) or len(A_val[0]) != len(B_val[0]):
                    raise ValueError("Semantic Error: Addition dimension mismatch")

            elif op == '-':
                if len(A_val) != len(B_val) or len(A_val[0]) != len(B_val[0]):
                    raise ValueError("Semantic Error: Subtraction dimension mismatch")

            elif op == '*':
                if len(A_val[0]) != len(B_val):
                    raise ValueError("Semantic Error: Multiplication dimension mismatch")

            self.symbol_table.insert(target, None)

        # IF CONDITION
        elif node[0] == 'if':
            _, var, _, _ = node
            self.symbol_table.lookup(var)

        # PRINT
        elif node[0] == 'print':
            _, name = node
            self.symbol_table.lookup(name)