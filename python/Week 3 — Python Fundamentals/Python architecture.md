
## Point 1 — Python Architecture

### 1. What is Python?

Python is a **high-level, general-purpose programming language**.

It is commonly used for:

- Automation
- System administration
- Monitoring
- API automation
- Cloud automation
- File and log processing
- DevOps / Platform Engineering

---

### 2. Python Source Code

The code written by us is called **source code**.

Example:

```
print("Hello")
```

Usually saved in a `.py` file:

```
app.py
```

---

### 3. Python Interpreter

The **Python interpreter** is responsible for executing Python programs.

Run a Python program:

```
python3 app.py
```

Check Python:

```
python3 --version
```

Find Python:

```
which python3
```

---

### 4. CPython

**CPython** is the standard and most widely used implementation of Python.

It is primarily implemented in **C**.

Simplified:

```
Python Code
    ↓
CPython
    ↓
Python Runtime
    ↓
Operating System
```

---

### 5. Bytecode

CPython compiles Python source code into **bytecode**.

```
.py source code
      ↓
   Bytecode
```

Bytecode is an **intermediate form of instructions** executed by the Python runtime.

It is **not native CPU machine code**.

---

### 6. `.pyc` Files

`.pyc` files contain compiled Python bytecode.

They are commonly stored inside:

```
__pycache__/
```

Example:

```
__pycache__/
    app.cpython-312.pyc
```

---

### 7. Python Virtual Machine (PVM)

The **Python Virtual Machine (PVM)** executes Python bytecode.

Simplified architecture:

```
Python Source Code
        ↓
      CPython
        ↓
     Bytecode
        ↓
Python Virtual Machine
        ↓
 Operating System
```

---

### 8. What Happens When We Run Python?

When we execute:

```
python3 app.py
```

the simplified process is:

```
app.py
  ↓
Python Source Code
  ↓
CPython
  ↓
Bytecode
  ↓
Python Virtual Machine
  ↓
Program Execution
```

---

### 9. Is Python Compiled or Interpreted?

A simple answer is:

> Python is an interpreted language.

But the more technically accurate answer for **CPython** is:

> **CPython compiles Python source code into bytecode, which is then executed by the Python Virtual Machine.**

---

### 10. Interactive Python

Start Python:

```
python3
```

You will see:

```
>>>
```

Example:

```
print("Hello")
2 + 3
```

Exit:

```
exit()
```

or:

```
Ctrl+D
```

---

## Complete Architecture

```
              Python Source Code
                     |
                     | .py
                     ↓
                   CPython
                     |
                     | compile
                     ↓
                  Bytecode
                     |
                     ↓
          Python Virtual Machine
                     |
                     ↓
            Operating System
                     |
                     ↓
             CPU / Memory / Disk
```

## Important Points to Remember

|Term|Meaning|
|---|---|
|Python|Programming language|
|CPython|Common Python implementation|
|`.py`|Python source-code file|
|Bytecode|Intermediate Python instructions|
|`.pyc`|File containing bytecode|
|`__pycache__`|Common location for `.pyc` files|
|PVM|Executes Python bytecode|
|`python3`|Command used to run Python|

### Key Interview Point

```
.py
 ↓
CPython
 ↓
Bytecode
 ↓
PVM
 ↓
Execution
```

This is all you need to retain for **Point 1 — Python Architecture**.