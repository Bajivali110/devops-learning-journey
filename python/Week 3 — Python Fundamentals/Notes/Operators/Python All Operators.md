
An **operator** performs an operation on one or more values.

Example:

```
a + b
```

`+` → operator  
`a`, `b` → operands

---

### 1. Arithmetic Operators

Used for mathematical calculations.

```
+    Addition
-    Subtraction
*    Multiplication
/    Division
//   Floor Division
%    Modulus / Remainder
**   Power
```

Example:

```
10 + 5
```

---

### 2. Assignment Operators

Used to assign or update values.

```
=    Assign
+=   Add and assign
-=   Subtract and assign
*=   Multiply and assign
/=   Divide and assign
%=   Modulus and assign
**=  Power and assign
//=  Floor division and assign
```

Example:

```
cpu = 50
cpu += 10
```

---

### 3. Comparison Operators

Used to compare values. Result is **`True` or `False`**.

```
==   Equal
!=   Not equal
>    Greater than
<    Less than
>=   Greater than or equal
<=   Less than or equal
```

Example:

```
cpu > 80
```

---

### 4. Logical Operators

Used to combine or reverse conditions.

```
and   Both conditions must be True
or    At least one condition must be True
not   Reverses True/False
```

Example:

```
cpu > 80 and memory > 80
```

---

### 5. Membership Operators

Used to check whether a value exists in a collection.

```
in       Exists
not in   Does not exist
```

Example:

```
"web01" in servers
```

Result:

```
True
```

---

### 6. Identity Operators

Used to check whether two variables refer to the **same object**.

```
is       Same object
is not   Different object
```

Example:

```
value is None
```

---

### 7. Bitwise Operators

Operate at the **binary/bit level**.

```
&    AND
|    OR
^    XOR
~    NOT
<<   Left shift
>>   Right shift
```

These are less important initially for your Python/Platform Engineering learning.

---

### 8. Operator Precedence

Determines **which operator Python evaluates first** when multiple operators are used.

Example:

```
10 + 5 * 2
```

Multiplication happens before addition.

Result:

```
20
```

Parentheses can change the order:

```
(10 + 5) * 2
```

Result:

```
30
```

---

## Quick Revision

|Type|Main purpose|
|---|---|
|**Arithmetic**|Calculations|
|**Assignment**|Assign/update values|
|**Comparison**|Compare values|
|**Logical**|Combine conditions|
|**Membership**|Check existence|
|**Identity**|Check object identity|
|**Bitwise**|Binary/bit operations|
|**Precedence**|Determines evaluation order|

### Our learning order

We'll now take them **individually**:

**Arithmetic → Assignment → Comparison → Logical → Membership → Identity → Bitwise → Precedence**

For each one, we'll do **detailed notes → examples → practice cases**.

