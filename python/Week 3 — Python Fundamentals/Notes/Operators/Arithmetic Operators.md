
# Python Arithmetic Operators — Detailed Notes

Arithmetic operators are used to **perform mathematical calculations** on numeric values such as `int` and `float`.

## Arithmetic operators

```
+    Addition
-    Subtraction
*    Multiplication
/    Division
//   Floor Division
%    Modulus / Remainder
**   Exponent / Power
```

---

## 1. Addition `+`

Adds two values.

```
a = 10
b = 5

result = a + b

print(result)
```

Output:

```
15
```

### With variables

```
cpu_1 = 40
cpu_2 = 30

total = cpu_1 + cpu_2

print(total)
```

Output:

```
70
```

### With floats

```
a = 10.5
b = 2.5

print(a + b)
```

Output:

```
13.0
```

### Important

`+` can also concatenate strings:

```
first = "web"
second = "01"

print(first + second)
```

Output:

```
web01
```

But you cannot add a string and an integer directly:

```
port = 22

print("Port: " + port)
```

❌ `TypeError`

You can convert it:

```
print("Port: " + str(port))
```

---

# 2. Subtraction `-`

Subtracts the second value from the first.

```
a = 10
b = 3

print(a - b)
```

Output:

```
7
```

### Practical example

```
total_disk = 500
used_disk = 320

free_disk = total_disk - used_disk

print(free_disk)
```

Output:

```
180
```

---

# 3. Multiplication `*`

Multiplies two values.

```
a = 10
b = 5

print(a * b)
```

Output:

```
50
```

### Practical example

```
servers = 5
cpu_per_server = 4

total_cpu = servers * cpu_per_server

print(total_cpu)
```

Output:

```
20
```

`*` also works with strings:

```
print("web" * 3)
```

Output:

```
webwebweb
```

---

# 4. Division `/`

Performs normal division.

```
a = 10
b = 3

print(a / b)
```

Output:

```
3.3333333333333335
```

### Important point

`/` returns a **float**.

Even:

```
print(10 / 2)
```

Output:

```
5.0
```

Not:

```
5
```

---

# 5. Floor Division `//`

Performs division and returns the **floor result**.

```
a = 10
b = 3

print(a // b)
```

Output:

```
3
```

Normal division:

```
10 / 3
```

→ `3.3333333333333335`

Floor division:

```
10 // 3
```

→ `3`

### Important

Do not define `//` simply as "remove decimal."

For positive numbers, it looks like removing the decimal:

```
10 // 3
```

→ `3`

But with negative numbers:

```
-10 // 3
```

→ `-4`

Because floor means going toward the **lower integer**, not merely truncating the decimal.

For your fundamentals, remember:

> `//` = floor division.

---

# 6. Modulus `%`

Returns the **remainder** after division.

```
print(10 % 3)
```

Output:

```
1
```

Because:

```
10 ÷ 3 = 3 remainder 1
```

### Another example

```
print(20 % 5)
```

Output:

```
0
```

There is no remainder.

### Very useful case — Even/Odd

```
number = 10

print(number % 2 == 0)
```

Output:

```
True
```

For an odd number:

```
number = 7

print(number % 2 == 0)
```

Output:

```
False
```

### Why?

```
10 % 2 = 0  → Even
7 % 2 = 1   → Odd
```

---

# 7. Exponent / Power `**`

Used to raise a number to a power.

```
print(2 ** 3)
```

Output:

```
8
```

Because:

```
2 × 2 × 2 = 8
```

Another example:

```
print(5 ** 2)
```

Output:

```
25
```

---

# 8. Operator Precedence

When multiple arithmetic operators appear in one expression, Python follows a specific order.

For example:

```
result = 10 + 5 * 2

print(result)
```

Output:

```
20
```

Why?

Python evaluates:

```
5 * 2 = 10
10 + 10 = 20
```

Multiplication happens before addition.

### Parentheses

Use parentheses when you want a specific calculation to happen first:

```
result = (10 + 5) * 2

print(result)
```

Output:

```
30
```

---

# 9. Arithmetic with Variables

You will normally use operators with variables rather than directly with numbers.

```
total_memory = 16
used_memory = 10

free_memory = total_memory - used_memory

print("Free memory:", free_memory, "GB")
```

Output:

```
Free memory: 6 GB
```

This is the type of calculation you'll eventually use in your **System Information Tool**.

---

# 10. Division by Zero

This is an important error case.

```
a = 10
b = 0

print(a / b)
```

❌ Python raises:

```
ZeroDivisionError
```

The same issue applies to:

```
10 // 0
```

and:

```
10 % 0
```

So:

> You cannot divide or calculate the remainder using zero as the divisor.

---

# Quick Revision Table

|Operator|Name|Example|Result|
|---|---|---|---|
|`+`|Addition|`10 + 3`|`13`|
|`-`|Subtraction|`10 - 3`|`7`|
|`*`|Multiplication|`10 * 3`|`30`|
|`/`|Division|`10 / 3`|`3.333...`|
|`//`|Floor division|`10 // 3`|`3`|
|`%`|Modulus|`10 % 3`|`1`|
|`**`|Power|`10 ** 3`|`1000`|

## What you should remember

```
+    → Add
-    → Subtract
*    → Multiply
/    → Normal division → float
//   → Floor division
%    → Remainder
**   → Power
```

For practice, we should now test **each operator with normal cases, edge cases, and invalid cases**, especially `/`, `//`, and `%`, because those are where the important behavior differences are.