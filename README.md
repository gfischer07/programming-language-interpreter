# Programming Language Interpreter

This project is a custom interpreted programming language implemented from scratch in Python. It was developed to explore the core components of language implementation, including lexical analysis, parsing and execution.

## Features

* Lexical analysis (scanner)
* Recursive-descent parser
* Abstract Syntax Tree (AST)
* Tree-walk interpreter using the Visitor pattern
* Variables and constants
* User-defined functions
* Arrays
* Prototype-based objects ("Doctrines")
* Control flow (`if`, `while`, `switch`)
* Runtime error reporting
* Simple Tkinter interface for writing and executing programs

## Language Overview

### Variable Declarations

```text
decree x;
decree x == 10;
seal decree y == 5;
```

### Output

```text
output x;
```

### Control Flow

```text
if (x > 5) {
    output x;
}
else {
    output 0;
}

while (x < 10) {
    x == x + 1;
}

switch (x) {
    case 1:
        output "one";
    default:
        output "other";
}
```

### Arrays

```text
decree arr == [10];
arr[0] == 42;
output arr[0];
```

### Objects (Doctrines)

```text
decree obj == ~void;

charter obj {
    decree value == 5;
}

output obj.value;
```

### Functions

Functions are defined using pipe-delimited parameters, followed by a body and a return expression.

```text
decree add == |a, b| >>
[
    decree result == a + b;
]
>> (result);

output add(2, 3);
```

### Comments

```text
# Single-line comment

// Single-line comment

/{
Multi-line
comment
}/
```

## Notes

This language intentionally uses different syntax from mainstream programming languages. In particular:

* `==` is the assignment operator.
* `=` is the equality operator.

## Technologies

* Python
* Tkinter
