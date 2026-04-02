from lexer import tokenize
from parser import Parser
from interpreter import Interpreter
from semantic import SemanticAnalyzer
from symbol_table import SymbolTable
from icg import ICG

print("Enter DSL code (type END to finish):")

lines = []
while True:
    line = input()

    if line.strip() == "END":
        break

    # 🔥 FILTER INVALID INPUT LINES
    if line.strip() and not line.lower().startswith("enter"):
        lines.append(line)

code = "\n".join(lines)

# LEXICAL
print("\n--- TOKENS ---")
tokens = tokenize(code)
for t in tokens:
    print(t)

# PARSER
print("\n--- AST ---")
parser = Parser(tokens)
ast = parser.parse()
for node in ast:
    print(node)

# SEMANTIC
print("\n--- SEMANTIC ANALYSIS ---")
symbols = SymbolTable()
semantic = SemanticAnalyzer(symbols)

for node in ast:
    try:
        semantic.check(node)
        print("✔ Semantic OK:", node)
    except Exception as e:
        print("❌", e)

# INTERMEDIATE CODE
print("\n--- INTERMEDIATE CODE ---")
icg = ICG()
for line in icg.generate(ast):
    print(line)

# EXECUTION
print("\n--- EXECUTION ---")
interpreter = Interpreter()
interpreter.execute(ast)

# SYMBOL TABLE
print("\n--- SYMBOL TABLE ---")
interpreter.symbols.display()