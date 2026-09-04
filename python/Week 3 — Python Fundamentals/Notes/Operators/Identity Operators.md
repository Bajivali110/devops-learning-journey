# Python — Identity Operators Notes

Identity operators are used to check whether **two variables refer to the same object in memory**.

There are two identity operators:

```
is
is not
```

---

## 1. `is` — Same Object

`is` checks whether two variables refer to the **same object**.

```
a = None

print(a is None)
```

Output:

```
True
```

A common and correct use of `is` is checking for `None`:

```
result = None

if result is None:
    print("No result")
```

Output:

```
No result
```

---

## 2. `is not` — Different Objects

`is not` checks whether two variables **do not refer to the same object**.

```
a = None

print(a is not None)
```

Output:

```
False
```

Because `a` refers to `None`.

---

# `is` vs `==`

This is the most important point.

### `==` checks values

```
a = 100
b = 100

print(a == b)
```

Output:

```
True
```

It asks:

> Do `a` and `b` have equal values?

### `is` checks object identity

```
a = None

print(a is None)
```

It asks:

> Does `a` refer to the `None` object?

---

## Do NOT normally use `is` for value comparison

Use:

```
a == b
```

when you want to compare values.

Use:

```
a is None
```

when checking for `None`.

### Simple rule

```
==      → Same value?
is      → Same object?
is not  → Different object?
```

---

# Real-World Example

Suppose a configuration value may be missing:

```
config = None

if config is None:
    print("Configuration is missing")
```

Output:

```
Configuration is missing
```

This is a very common Python pattern.

---

## Quick Notes

|Operator|Purpose|Example|
|---|---|---|
|`is`|Checks same object|`x is None`|
|`is not`|Checks different object|`x is not None`|

### Remember

```
# Value comparison
status == "running"

# Identity check
result is None
```

**Identity Operators are complete.** The next operator category is **Bitwise Operators**.