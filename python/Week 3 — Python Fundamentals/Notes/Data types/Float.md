
# Python `float` — Notes

## 1. What is `float`?

`float` is a Python data type used to represent **numbers containing a decimal/fractional part**.

```
cpu_usage = 72.5
memory_usage = 81.75
response_time = 0.245
```

Check the type:

```
print(type(cpu_usage))
```

Output:

```
<class 'float'>
```

---

## 2. Creating a Float

```
x = 10.5
y = 25.75
z = 0.5
```

A value with `.0` is also a float:

```
x = 10.0

print(type(x))
```

Output:

```
<class 'float'>
```

Remember:

```
10     → int
10.0   → float
```

---

## 3. Positive, Negative and Zero

All of these are valid floats:

```
x = 10.5
x = -10.5
x = 0.0
```

---

## 4. Float Arithmetic

```
a = 10.5
b = 2.5
```

### Addition

```
print(a + b)
```

```
13.0
```

### Subtraction

```
print(a - b)
```

```
8.0
```

### Multiplication

```
print(a * b)
```

```
26.25
```

### Division

```
print(a / b)
```

```
4.2
```

---

## 5. `int` + `float`

Python can perform calculations between `int` and `float`.

```
x = 10
y = 2.5

result = x + y

print(result)
print(type(result))
```

Output:

```
12.5
<class 'float'>
```

Generally:

```
int + float → float
int * float → float
```

---

## 6. `float()` Conversion

Convert a string into a float:

```
value = "82.5"

number = float(value)

print(number)
print(type(number))
```

Output:

```
82.5
<class 'float'>
```

You can also convert an integer:

```
number = float(100)

print(number)
```

Output:

```
100.0
```

---

## 7. `input()` and `float`

`input()` always returns a string.

```
cpu = input("Enter CPU usage: ")
```

Even if you enter:

```
82.5
```

the datatype is:

```
str
```

Convert it:

```
cpu = float(input("Enter CPU usage: "))
```

Now:

```
print(type(cpu))
```

returns:

```
<class 'float'>
```

---

## 8. `float` → `int`

You can convert a float to an integer:

```
value = 10.75

number = int(value)

print(number)
```

Output:

```
10
```

### Important

`int()` **does not round**.

```
int(10.99)
```

returns:

```
10
```

It removes the fractional part.

---

## 9. Division Produces Float

The `/` operator produces a float:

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

Even though `10` and `2` are both integers.

Remember:

```
10 / 2 → 5.0
```

not:

```
10 / 2 → 5
```

---

## 10. `round()`

Use `round()` to round a float.

```
value = 10.56789

print(round(value, 2))
```

Output:

```
10.57
```

Another example:

```
cpu = 82.5678

print(round(cpu, 2))
```

Output:

```
82.57
```

---

## 11. Float Formatting

For displaying a specific number of decimal places, use an f-string.

```
cpu = 82.5678

print(f"CPU Usage: {cpu:.2f}%")
```

Output:

```
CPU Usage: 82.57%
```

Examples:

```
value = 10.56789

print(f"{value:.1f}")
print(f"{value:.2f}")
print(f"{value:.3f}")
```

Output:

```
10.6
10.57
10.568
```

`.2f` means **2 digits after the decimal point**.

---

## 12. Float Comparison

Floats can be compared using:

```
==
!=
>
<
>=
<=
```

Example:

```
cpu = 82.5

if cpu >= 80:
    print("WARNING")
```

---

## 13. Float Precision Problem

Floating-point numbers can have precision limitations.

Example:

```
x = 0.1
y = 0.2

print(x + y)
```

You may get:

```
0.30000000000000004
```

instead of:

```
0.3
```

This happens because many decimal values cannot be represented exactly using binary floating-point.

This is **not a Python bug**.

---

## 14. Avoid Blind Float Equality

Don't blindly rely on:

```
0.1 + 0.2 == 0.3
```

because it can return:

```
False
```

For approximate comparisons, a tolerance can be used:

```
value = 0.1 + 0.2

if abs(value - 0.3) < 0.000001:
    print("Approximately equal")
```

Later, `math.isclose()` is a cleaner standard-library solution.

---

## 15. Invalid Float Conversion

This works:

```
float("82.5")
```

This does not:

```
float("hello")
```

It raises:

```
ValueError
```

For user input:

```
value = input("Enter CPU usage: ")

try:
    cpu = float(value)
    print(f"CPU = {cpu}%")
except ValueError:
    print("Invalid CPU value")
```

---

# Production Examples

## CPU Usage

```
cpu = float(input("Enter CPU usage: "))

if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

## Memory Usage

```
memory = float(input("Enter memory usage: "))

if memory >= 90:
    print("CRITICAL")
elif memory >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

## Response Time

```
response_time = 0.245

if response_time > 1.0:
    print("Slow response")
else:
    print("Normal response")
```

These are realistic uses of `float` in monitoring and automation.

---

# `int` vs `float` vs `str`

|Value|Type|
|---|---|
|`10`|`int`|
|`10.0`|`float`|
|`-10`|`int`|
|`-10.5`|`float`|
|`"10"`|`str`|
|`"10.5"`|`str`|

---

# Important Functions

|Function|Purpose|
|---|---|
|`float()`|Convert value to float|
|`int()`|Convert float to integer|
|`type()`|Check datatype|
|`round()`|Round a number|
|`abs()`|Absolute value|

---

# Must Remember

```
10        # int
10.0      # float
"10.0"    # str
```

```
float("10.5")     # str → float
int(10.5)         # float → int
```

```
10 / 2            # 5.0
```

```
round(10.567, 2)  # 10.57
```

```
f"{10.567:.2f}"   # "10.57"
```

And the most important automation pattern:

```
cpu = float(input("Enter CPU usage: "))
```

**`float` is now covered.** The next topic in the datatype sequence should be the next single point only, without combining multiple topics.