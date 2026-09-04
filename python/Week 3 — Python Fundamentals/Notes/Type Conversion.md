
## 1. What is Type Conversion?

Type conversion means **changing a value from one data type to another**.

Common functions:

```
int()
float()
str()
bool()
```

---

## 2. Common Valid Conversions

### String → Integer

```
x = "100"
x = int(x)
```

Result:

```
100
```

### String → Float

```
x = "10.5"
x = float(x)
```

Result:

```
10.5
```

### Integer → Float

```
x = 10
x = float(x)
```

Result:

```
10.0
```

### Float → Integer

```
x = 10.8
x = int(x)
```

Result:

```
10
```

`int()` removes the decimal part; it does **not round**.

### Integer → String

```
x = 100
x = str(x)
```

Result:

```
"100"
```

---

## 3. Input and Type Conversion

`input()` always returns a string.

```
port = input("Enter port: ")
```

Even if you enter:

```
2023
```

the value is:

```
"2023"
```

Convert it when you need a number:

```
port = int(input("Enter port: "))
```

---

## 4. Invalid Conversions

Some conversions fail because the value cannot be converted to the requested type.

```
int("hello")
```

❌ `ValueError`

```
int("10.5")
```

❌ `ValueError`

```
float("hello")
```

❌ `ValueError`

```
int([10, 20])
```

❌ `TypeError`

```
int(None)
```

❌ `TypeError`

---

## 5. Important Examples

```
int("100")       # ✅
float("10.5")    # ✅
int(10.8)        # ✅ → 10
str(100)         # ✅

int("hello")     # ❌
int("10.5")      # ❌
float("hello")   # ❌
int(None)        # ❌
```

### Simple rule

> **The conversion function must be compatible with the value being converted.**

**Type Conversion — Complete ✅**