# DSL Compiler for Matrix Operations

## 📌 Overview

This project implements a Domain Specific Language (DSL) compiler for matrix computations. It performs lexical analysis, syntax analysis, semantic analysis, intermediate code generation, and execution.

## 🚀 Features

* Matrix operations: Addition, Subtraction, Multiplication
* Conditional execution using `if`
* Determinant function
* Semantic error handling
* Intermediate code generation (3-address code)
* Symbol table management

## 🧠 Compiler Phases

1. Lexical Analysis
2. Syntax Analysis (Parsing)
3. Semantic Analysis
4. Intermediate Code Generation
5. Execution

## ▶️ How to Run

```bash
python main.py
```

Enter DSL code and end with:

```
END
```

## 🧪 Example Input

```
A = [[1,2],[3,4]]
B = [[5,6],[7,8]]

C = A + B
print C
END
```

## 📊 Output

```
[6, 8]
[10, 12]
```

## 👨‍💻 Author

T. Sai Vikhil Reddy
