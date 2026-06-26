# Programming Language Interpreter

This project is a custom interpreted programming language implemented from scratch in Python. It was developed to explore the complete process of language implementation, from lexical analysis and parsing through to execution using an Abstract Syntax Tree (AST).

Rather than relying on existing compiler or interpreter frameworks, each stage of the language pipeline was implemented manually to gain a deeper understanding of how programming languages work internally.

## Features

* Lexical analysis (scanner)
* Recursive-descent parser
* Abstract Syntax Tree (AST)
* Tree-walk interpreter using the Visitor pattern
* Variables and constants
* User-defined functions
* Arrays
* Prototype-based object system
* Control flow (`if`, `while`, `switch`)
* Runtime error reporting
* Interactive Tkinter interface

---

# Language Overview

## Variables

Variables are declared using the `decree` keyword.

```text
decree x == 5;
seal decree pi == 3.14159;
```

`decree` creates a mutable variable, while `seal decree` creates a constant.

---

## Output

```text
output "Hello World";
output x;
```

---

## Control Flow

### If Statements

```text
if (x > 10) {
    output "Large";
}
else {
    output "Small";
}
```

### While Loops

```text
while (x < 10) {
    x == x + 1;
}
```

### Switch Statements

```text
switch (x) {
    case 1:
        output "One";
    case 2:
        output "Two";
    default:
        output "Other";
}
```

---

## Arrays

Arrays are created with a fixed size.

```text
decree values == [10];

values[0] == 42;
output values[0];
```

---

## Prototype-Based Objects

Instead of classes, the language uses **prototype-based objects**.

Each object (called a **Doctrine**) stores its own attributes together with a reference to a prototype object. When an attribute is accessed, the interpreter first searches the object itself. If the attribute is not found, the lookup continues recursively through the prototype chain until either a matching attribute is found or the chain ends.

This is similar to the object model used by languages such as JavaScript.

A new Doctrine is created using the `~` operator.

```text
decree animal == ~void;
```

Attributes are added using a `charter`.

```text
charter animal {
    decree legs == 4;
    decree sound == "unknown";
}
```

Objects can inherit from existing objects by using them as a prototype.

```text
decree dog == ~animal;

charter dog {
    decree sound == "woof";
}
```

Now:

```text
dog.sound
```

returns `"woof"`, while

```text
dog.legs
```

is inherited from `animal`.

Attributes are accessed using dot notation.

```text
output dog.sound;
output dog.legs;
```

---

## Functions

Functions are first-class values.

They are declared using pipe-delimited parameters, followed by a body and a return expression.

```text
decree add == |a, b| >>
[
    decree result == a + b;
]
>> (result);

output add(2, 3);
```

---

## Comments

Single-line comments:

```text
# Comment

// Comment
```

Multi-line comments:

```text
/{
This is
a block
comment.
}/
```

---

## Notes

Some syntax intentionally differs from mainstream programming languages.

* `==` is the assignment operator.
* `=` is the equality operator.

---

## Technologies

* Python
* Tkinter
