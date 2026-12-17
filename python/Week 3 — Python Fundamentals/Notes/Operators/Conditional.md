# Python — Conditional / Ternary Operator Notes

The **Conditional Operator** is a short way to write a simple `if-else` condition in **one line**.

It is also called the **Ternary Operator**.

---

## 1. Syntax

```
value_if_true if condition else value_if_false
```

Read it from the middle:

> **If condition is True → take the first value, otherwise → take the second value.**

---

## 2. Simple Example

```
age = 20

result = "Adult" if age >= 18 else "Minor"

print(result)
```

Output:

```
Adult
```

Because:

```
age >= 18
20 >= 18 → True
```

So `"Adult"` is selected.

---

## 3. If the Condition is False

```
age = 15

result = "Adult" if age >= 18 else "Minor"

print(result)
```

Output:

```
Minor
```

Because:

```
15 >= 18 → False
```

So `"Minor"` is selected.

---

# 4. Real-Time Server Example

```
server_running = True

status = "UP" if server_running else "DOWN"

print(status)
```

Output:

```
UP
```

If:

```
server_running = False
```

Output:

```
DOWN
```

---

# 5. Compare With Normal `if-else`

### Normal version

```
if server_running:
    status = "UP"
else:
    status = "DOWN"
```

### Ternary version

```
status = "UP" if server_running else "DOWN"
```

Both produce the same result.

The ternary version is simply **shorter**.

---

# 6. Another Example — CPU Status

```
cpu = 90

status = "HIGH" if cpu > 80 else "NORMAL"

print(status)
```

Output:

```
HIGH
```

If CPU is:

```
cpu = 60
```

Output:

```
NORMAL
```

---

# 7. Important Rule

The general pattern is:

```
A if condition else B
```

Think:

```
          condition
             ↓
A  ← True -------- False →  B
```

For example:

```
status = "HIGH" if cpu > 80 else "NORMAL"
```

Means:

```
cpu > 80 is True  → "HIGH"
cpu > 80 is False → "NORMAL"
```

---

## Quick Notes

```
Conditional / Ternary Operator

Purpose:
Write a simple if-else decision in one line.

Syntax:
value_if_true if condition else value_if_false
```

Example:

```
result = "PASS" if marks >= 40 else "FAIL"
```

Remember:

```
condition True  → first value
condition False → second value
```

### Operators are now complete

We have covered all 8 categories:

```
1. Arithmetic
2. Assignment
3. Comparison
4. Logical
5. Membership
6. Identity
7. Bitwise
8. Conditional / Ternary
```

The **next Python fundamentals topic** should be **Conditional Statements: `if`, `elif`, and `else`**.