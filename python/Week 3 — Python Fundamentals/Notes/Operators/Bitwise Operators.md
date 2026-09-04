
# Python Bitwise Operators — Detailed Notes

Bitwise operators work on the **individual binary bits** of integers.

Python has **6 bitwise operators**:

|Operator|Name|
|---|---|
|`&`|Bitwise AND|
|`|`|
|`^`|Bitwise XOR|
|`~`|Bitwise NOT|
|`<<`|Left Shift|
|`>>`|Right Shift|

---

# First: Understand Binary

Before bitwise operators, understand this:

```
Decimal:  5
Binary:   0101
```

For 4-bit examples, the positions are:

```
8   4   2   1
```

For example:

```
5 = 0101
```

because:

```
0×8 + 1×4 + 0×2 + 1×1
= 0 + 4 + 0 + 1
= 5
```

And:

```
3 = 0011
```

because:

```
0×8 + 0×4 + 1×2 + 1×1
= 3
```

---

# 1. Bitwise AND — `&`

### Meaning

`&` compares two binary numbers bit by bit.

The rule:

```
1 & 1 → 1
1 & 0 → 0
0 & 1 → 0
0 & 0 → 0
```

### Easy rule

> **Both must be `1` to get `1`.**

### Example

```
a = 5
b = 3

print(a & b)
```

Convert:

```
5 = 0101
3 = 0011
```

Compare:

```
    0 1 0 1
    0 0 1 1
    --------
&   0 0 0 1
```

`0001` = `1`

Therefore:

```
5 & 3 = 1
```

### Common practical use

AND is commonly used to **check whether a particular bit/flag is set**.

---

# 2. Bitwise OR — `|`

### Meaning

`|` compares two binary numbers bit by bit.

The rule:

```
1 | 1 → 1
1 | 0 → 1
0 | 1 → 1
0 | 0 → 0
```

### Easy rule

> **If either one is `1`, result is `1`.**

### Example

```
a = 5
b = 3

print(a | b)
```

Convert:

```
5 = 0101
3 = 0011
```

Now:

```
    0 1 0 1
    0 0 1 1
    --------
|   0 1 1 1
```

`0111` = `7`

Therefore:

```
5 | 3 = 7
```

### Common practical use

OR is commonly used to **combine flags or permissions**.

For example:

```
Read  = 001
Write = 010
```

Combine:

```
001
010
---
011
```

So both permissions are enabled.

---

# 3. Bitwise XOR — `^`

### Meaning

XOR means **Exclusive OR**.

The rule:

```
0 ^ 0 → 0
0 ^ 1 → 1
1 ^ 0 → 1
1 ^ 1 → 0
```

### Easy rule

> **Different → `1`**  
> **Same → `0`**

### Example

```
a = 5
b = 3

print(a ^ b)
```

Binary:

```
5 = 0101
3 = 0011
```

Compare:

```
    0 1 0 1
    0 0 1 1
    --------
^   0 1 1 0
```

`0110` = `6`

Therefore:

```
5 ^ 3 = 6
```

### Common practical use

XOR is commonly used for **toggling bits/flags** and in some low-level algorithms.

---

# 4. Bitwise NOT — `~`

This one is different from `&`, `|`, and `^`.

`~` works on **one number**.

It flips the bits:

```
0 → 1
1 → 0
```

Example:

```
a = 5

print(~a)
```

Output:

```
-6
```

### Why `-6`?

This is where Python's signed integer representation matters.

For Python, you can use this simple rule:

```
~x = -(x + 1)
```

Therefore:

```
~5
= -(5 + 1)
= -6
```

So:

```
~5 = -6
```

### Important

Don't confuse:

```
not
```

with:

```
~
```

`not` is a **logical operator**.

```
not True
```

gives:

```
False
```

`~` is a **bitwise operator**:

```
~5
```

gives:

```
-6
```

---

# 5. Left Shift — `<<`

`<<` moves the bits toward the **left**.

Example:

```
a = 5

print(a << 1)
```

First:

```
5 = 0101
```

Shift left by 1:

```
0101 << 1
```

Conceptually:

```
1010
```

`1010` = `10`.

Therefore:

```
5 << 1 = 10
```

### More examples

```
print(5 << 1)
print(5 << 2)
print(5 << 3)
```

Results:

```
10
20
40
```

For positive integers, you can think of:

```
x << 1 → x × 2
x << 2 → x × 4
x << 3 → x × 8
```

Generally:

```
x << n → x × 2ⁿ
```

---

# 6. Right Shift — `>>`

`>>` moves the bits toward the **right**.

Example:

```
a = 20

print(a >> 1)
```

Binary:

```
20 = 10100
```

Shift right:

```
10100 >> 1
```

Result:

```
01010
```

`01010` = `10`.

Therefore:

```
20 >> 1 = 10
```

### More examples

```
print(20 >> 1)
print(20 >> 2)
print(20 >> 3)
```

For positive integers:

```
20 >> 1 = 10
20 >> 2 = 5
20 >> 3 = 2
```

You can think of right shifting a positive integer as approximately **dividing by powers of 2**, with the result rounded down.

---

# All 6 Together

```
&   → AND
|   → OR
^   → XOR
~   → NOT
<<  → Left Shift
>>  → Right Shift
```

## Easy Memory Table

|Operator|Easy meaning|Example|
|---|---|---|
|`&`|Both `1` → `1`|`5 & 3 = 1`|
|`|`|Either `1` → `1`|
|`^`|Different → `1`|`5 ^ 3 = 6`|
|`~`|Flip bits|`~5 = -6`|
|`<<`|Move bits left|`5 << 1 = 10`|
|`>>`|Move bits right|`20 >> 1 = 10`|

### The 3 most important to understand first

```
&  → Check / compare bits
|  → Combine bits
^  → Toggle / different bits
```

Then:

```
~  → Flip bits
<< → Shift left
>> → Shift right
```

For your Python learning, **don't just memorize these operators**. You should be able to take something like:

```
5 & 3
```

convert:

```
5 = 0101
3 = 0011
```

and manually calculate the result.