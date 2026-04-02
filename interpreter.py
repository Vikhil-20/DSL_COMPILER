from utils import *
from symbol_table import SymbolTable

class Interpreter:
    def __init__(self):
        self.symbols = SymbolTable()

    def execute(self, ast):
        for node in ast:
            print(f"\nProcessing: {node}")

            try:
                if node[0] == 'assign_matrix':
                    _, name, val = node
                    self.symbols.insert(name, val)

                elif node[0] == 'assign_op':
                    _, target, A, op, B = node

                    A_val = self.symbols.lookup(A)
                    B_val = self.symbols.lookup(B)

                    if op == '+':
                        res = add_matrix(A_val, B_val)
                    elif op == '-':
                        res = sub_matrix(A_val, B_val)
                    elif op == '*':
                        res = mul_matrix(A_val, B_val)

                    self.symbols.insert(target, res)
                    print(f"{target} = {res}")

                elif node[0] == 'print':
                    _, name = node
                    val = self.symbols.lookup(name)
                    for row in val:
                        print(row)

                elif node[0] == 'if':
                    _, var, val, stmt = node
                    d = determinant(self.symbols.lookup(var))
                    print(f"det({var}) = {d}")

                    if d > val:
                        print("Condition TRUE")
                        self.execute([stmt])
                    else:
                        print("Condition FALSE")

            except Exception as e:
                print(f"❌ Runtime Error: {e}")