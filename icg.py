class ICG:
    def __init__(self):
        self.temp = 0

    def new_temp(self):
        self.temp += 1
        return f"t{self.temp}"

    def generate(self, ast):
        code = []
        for node in ast:
            if node[0] == 'assign_op':
                _, target, A, op, B = node
                t = self.new_temp()
                code.append(f"{t} = {A} {op} {B}")
                code.append(f"{target} = {t}")
        return code