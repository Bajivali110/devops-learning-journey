
# Python `int` — Integer

## 1. What is `int`?

`int` represents **whole numbers** without a decimal part.

```
age = 25
port = 3023
server_count = 10
disk_size = 500
```

Check the datatype:

```
print(type(port))
```

Output:

```
<class 'int'>
```

---

## 2. Types of Integers

### Positive integer

```
x = 100
```

### Negative integer

```
x = -100
```

### Zero

```
x = 0
```

All three are `int`.

---

## 3. Integer Operations

|Operator|Meaning|Example|Result|
|---|---|---|---|
|`+`|Addition|`10 + 5`|`15`|
|`-`|Subtraction|`10 - 5`|`5`|
|`*`|Multiplication|`10 * 5`|`50`|
|`/`|Division|`10 / 5`|`2.0`|
|`//`|Floor division|`10 // 3`|`3`|
|`%`|Remainder|`10 % 3`|`1`|
|`**`|Power|`2 ** 3`|`8`|

### Important

`/` produces a `float`:

```
result = 10 / 2

print(result)
print(type(result))
```

Output:

```
5.0
<class 'float'>
```

`//` gives an integer result for integer operands:

```
result = 10 // 3
```

Output:

```
3
```

---

## 4. `int()` Conversion

Convert a string into an integer:

```
port = "3023"

port = int(port)

print(type(port))
```

Output:

```
<class 'int'>
```

This is very important in automation because values from input, environment variables, and configuration are often received as strings.

---

## 5. `input()` Returns `str`

This is one of the most important rules:

```
port = input("Enter port: ")

print(type(port))
```

Even if you enter:

```
3023
```

the type is:

```
<class 'str'>
```

Therefore:

```
port = int(input("Enter port: "))
```

Now `port` is an integer.

---

## 6. String vs Integer

These are different:

```
port = 3023
```

→ `int`

```
port = "3023"
```

→ `str`

Example:

```
print(3023 + 1)
```

Output:

```
3024
```

But:

```
print("3023" + "1")
```

Output:

```
30231
```

The first performs arithmetic; the second concatenates strings.

---

## 7. Comparison Operators

Integers can be compared:

```
port = 3023

print(port == 3023)
print(port != 3023)
print(port > 3000)
print(port < 4000)
print(port >= 3023)
print(port <= 3023)
```

Results are:

```
True
False
True
True
True
True
```

These comparisons are heavily used in automation and monitoring scripts.

---

## 8. Integer with `if`

```
port = 3023

if port == 3023:
    print("Application is running on expected port")
```

Another example:

```
disk_usage = 85

if disk_usage >= 90:
    print("CRITICAL")
elif disk_usage >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

---

## 9. `%` Remainder Operator

`%` returns the remainder.

```
result = 10 % 3

print(result)
```

Output:

```
1
```

Useful example:

```
number = 10

if number % 2 == 0:
    print("Even")
```

---

## 10. `int()` and Invalid Values

This works:

```
number = int("100")
```

This fails:

```
number = int("hello")
```

Python raises:

```
ValueError
```

You can handle invalid input:

```
value = input("Enter a number: ")

try:
    number = int(value)
    print(number)
except ValueError:
    print("Invalid integer")
```

---

## 11. Useful Functions with Integers

### `abs()`

Returns absolute value:

```
print(abs(-100))
```

Output:

```
100
```

### `max()`

```
print(max(10, 20, 5))
```

Output:

```
20
```

### `min()`

```
print(min(10, 20, 5))
```

Output:

```
5
```

### `sum()`

```
numbers = [10, 20, 30]

print(sum(numbers))
```

Output:

```
60
```

---

# Production Examples

### Port validation

```
port = 3023

if 1 <= port <= 65535:
    print("Valid port")
else:
    print("Invalid port")
```

### Server count

```
server_count = 5

if server_count > 0:
    print(f"{server_count} servers available")
else:
    print("No servers available")
```

### Convert command/config value

```
port = "3023"

port = int(port)

if port == 3023:
    print("Correct application port")
```

---

# Important Rules to Remember

### Rule 1

```
100
```

is `int`.

### Rule 2

```
"100"
```

is `str`.

### Rule 3

```
input()
```

always returns `str`.

### Rule 4

Convert string to integer:

```
int("100")
```

### Rule 5

`/` produces a `float`:

```
10 / 2      # 5.0
```

### Rule 6

`//` performs floor division:

```
10 // 3     # 3
```

### Rule 7

`%` gives remainder:

```
10 % 3      # 1
```

### Rule 8

Don't mix `str` and `int` directly:

```
"Port: " + 3023     # ❌
```

Use:

```
"Port: " + str(3023)    # ✅
```

or preferably:

```
f"Port: {3023}"         # ✅
```

---

## `int` — Must-Know Checklist

Before moving to the next topic, you should be comfortable with:

- [ ]  What `int` means
- [ ]  Positive/negative/zero integers
- [ ]  `type()`
- [ ]  `+`, `-`, `*`
- [ ]  `/` vs `//`
- [ ]  `%`
- [ ]  `**`
- [ ]  `int()` conversion
- [ ]  `input()` returning `str`
- [ ]  `str` vs `int`
- [ ]  Integer comparisons
- [ ]  `if` with integers
- [ ]  `ValueError` from invalid conversion
- [ ]  `abs()`, `min()`, `max()`, `sum()`

**Next topic should be `float`, but only after we finish practicing `int`.**