## 1. What is `elif`?

`elif` means **"else if"**.

We use it when we have **more than one condition** to check.

Basic structure:

```
if condition1:
    # code
elif condition2:
    # code
```

Example:

```
cpu = 70

if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

Python checks the conditions **from top to bottom**.

```
cpu = 70

70 > 80 → False
       ↓
70 > 50 → True
       ↓
Print "Medium CPU"
```

---

# 2. Why do we need `elif`?

Suppose you only use `if`:

```
cpu = 70

if cpu > 80:
    print("High CPU")

if cpu > 50:
    print("Medium CPU")
```

The second `if` is checked independently.

With `elif`:

```
cpu = 70

if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

Python treats them as **one decision chain**.

---

# 3. `if` + `elif`

You can have multiple `elif` statements.

```
cpu = 70

if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
elif cpu > 30:
    print("Low CPU")
```

The structure is:

```
if
 ↓
check condition 1
 ↓
elif
 ↓
check condition 2
 ↓
elif
 ↓
check condition 3
```

---

# 4. Python checks from top to bottom

This is the most important rule.

```
cpu = 85

if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
elif cpu > 30:
    print("Low CPU")
```

Python checks:

```
85 > 80 → True
```

It prints:

```
High CPU
```

Then it **stops checking the remaining `elif` conditions**.

It does not print:

```
Medium CPU
Low CPU
```

---

# 5. Order matters

Consider:

```
cpu = 85

if cpu > 50:
    print("Medium CPU")
elif cpu > 80:
    print("High CPU")
```

This is logically problematic.

Why?

Because:

```
85 > 50 → True
```

Python immediately prints:

```
Medium CPU
```

It never reaches:

```
elif cpu > 80:
```

So put **more specific/high-priority conditions first**.

Better:

```
if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

---

# 6. Real Platform Engineering Example

Suppose we monitor CPU usage.

```
cpu = 95

if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
elif cpu >= 50:
    print("NORMAL")
```

Possible classifications:

```
90% or more → CRITICAL
80%–89%     → WARNING
50%–79%     → NORMAL
```

The important concept is that the **first matching condition wins**.

---

# 7. Another Example: Disk

```
disk = 92

if disk >= 90:
    print("CRITICAL: Disk almost full")
elif disk >= 80:
    print("WARNING: Disk usage high")
elif disk >= 50:
    print("Disk usage normal")
```

With:

```
disk = 92
```

Python checks:

```
92 >= 90 → True
```

So:

```
CRITICAL: Disk almost full
```

---

# 8. Another Example: RAM

```
memory = 75

if memory >= 90:
    print("CRITICAL")
elif memory >= 80:
    print("WARNING")
elif memory >= 50:
    print("NORMAL")
```

For:

```
memory = 75
```

the result is:

```
NORMAL
```

because:

```
75 >= 90 → False
75 >= 80 → False
75 >= 50 → True
```

---

# 9. `elif` can compare strings

It isn't only for numbers.

```
os_name = "Linux"

if os_name == "Windows":
    print("Windows server")
elif os_name == "Linux":
    print("Linux server")
```

Output:

```
Linux server
```

---

# 10. `elif` with your `platform` module

This connects directly with what you've already learned.

```
import platform

os_name = platform.system()

if os_name == "Linux":
    print("Linux server")
elif os_name == "Windows":
    print("Windows server")
elif os_name == "Darwin":
    print("macOS system")
```

The value comes from:

```
platform.system()
```

and `elif` decides what to do with it.

---

# 11. `elif` can use Boolean conditions

Example:

```
cpu = 75
memory = 60

if cpu > 80:
    print("CPU problem")
elif memory > 80:
    print("Memory problem")
elif cpu < 30:
    print("CPU is normal")
```

Python evaluates each condition in order.

---

# 12. Difference between `if` and `elif`

### Multiple independent `if`

```
if condition1:
    ...
    
if condition2:
    ...
```

Both conditions can execute.

### `if` + `elif`

```
if condition1:
    ...
elif condition2:
    ...
```

Only **one branch** of that chain executes.

Think:

```
Multiple if
    ↓
Each condition is independent

if + elif
    ↓
One decision chain
    ↓
First True condition wins
```

---

# 13. `elif` without `if` is not allowed

This is wrong:

```
elif cpu > 50:
    print("Medium CPU")
```

You must have an `if` first:

```
if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

---

# 14. `elif` doesn't have to be followed by another `elif`

This is perfectly valid:

```
if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

You can have:

```
if
elif
```

or:

```
if
elif
elif
elif
```

Later, we can add:

```
else
```

---

# 15. Important syntax

Correct:

```
if cpu > 80:
    print("High CPU")
elif cpu > 50:
    print("Medium CPU")
```

Remember:

```
if       → starts the decision
elif     → checks another condition
:        → starts the block
indent   → code belonging to the condition
```

---

# 16. Practical Platform Engineering Pattern

This pattern is worth remembering:

```
if metric >= critical_threshold:
    print("CRITICAL")
elif metric >= warning_threshold:
    print("WARNING")
else:
    print("HEALTHY")
```

For example:

```
cpu = 72

if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("HEALTHY")
```

We'll study `else` next, so **don't worry about it yet**.

---

# Key Notes to Remember

```
elif = else if
```

### Rules:

1. `elif` comes after `if`.
2. You can have multiple `elif`.
3. Conditions are checked from **top to bottom**.
4. The **first True condition wins**.
5. Once one branch executes, the remaining `elif` branches are skipped.
6. The order of conditions matters.
7. `elif` is useful when you need to classify something into different states.