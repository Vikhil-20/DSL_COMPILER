class SymbolTable:
    def __init__(self):
        self.table = {}

    def insert(self, name, value):
        self.table[name] = value

    def lookup(self, name):
        if name not in self.table:
            raise ValueError(f"Undefined variable: {name}")
        return self.table[name]

    def display(self):
        for k, v in self.table.items():
            print(f"{k} = {v}")