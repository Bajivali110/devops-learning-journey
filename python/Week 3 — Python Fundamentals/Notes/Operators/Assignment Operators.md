
# Python — Assignment Operators

Assignment operators are used to **assign a value to a variable or update the existing value**.

## 1. `=` — Assignment

Stores a value in a variable.

```
server = "web01"
port = 2023
```

Think:

```
variable = value
```

Example:

```
x = 10

print(x)
```

Output:

```
10
```

---

## 2. `+=` — Add and Assign

Adds a value and stores the result back into the variable.

```
x = 10
x += 5
```

Same as:

```
x = x + 5
```

Result:

```
15
```

---

## 3. `-=` — Subtract and Assign

```
x = 10
x -= 3
```

Same as:

```
x = x - 3
```

Result:

```
7
```

---

## 4. `*=` — Multiply and Assign

```
x = 10
x *= 3
```

Same as:

```
x = x * 3
```

Result:

```
30
```

---

## 5. `/=` — Divide and Assign

```
x = 10
x /= 2
```

Same as:

```
x = x / 2
```

Result:

```
5.0
```

Remember: `/` normally produces a `float`.

---

## 6. `//=` — Floor Divide and Assign

```
x = 10
x //= 3
```

Same as:

```
x = x // 3
```

Result:

```
3
```

---

## 7. `%=` — Modulus and Assign

Stores the remainder.

```
x = 10
x %= 3
```

Same as:

```
x = x % 3
```

Result:

```
1
```

---

## 8. `**=` — Power and Assign

```
x = 5
x **= 2
```

Same as:

```
x = x ** 2
```

Result:

```
25
```

---

# Quick Reference

|Operator|Meaning|Example|Equivalent|
|---|---|---|---|
|`=`|Assign|`x = 10`|—|
|`+=`|Add & assign|`x += 5`|`x = x + 5`|
|`-=`|Subtract & assign|`x -= 5`|`x = x - 5`|
|`*=`|Multiply & assign|`x *= 5`|`x = x * 5`|
|`/=`|Divide & assign|`x /= 5`|`x = x / 5`|
|`//=`|Floor divide & assign|`x //= 5`|`x = x // 5`|
|`%=`|Modulus & assign|`x %= 5`|`x = x % 5`|
|`**=`|Power & assign|`x **= 5`|`x = x ** 5`|

### Most important distinction

```
x = 10
```

**Assignment** → stores `10`.

```
x == 10
```

**Comparison** → checks whether `x` equals `10`.

Assignment Operators are **complete**. ✅

**Next: Comparison Operators** — `==`, `!=`, `>`, `<`, `>=`, `<=`.