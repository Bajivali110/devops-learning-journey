# Week 4 — Boolean Logic

Boolean logic is used when your Python program needs to make a decision based on **multiple conditions**.

The three main Boolean operators are:

```
and
or
not
```

Before using them, understand that Python conditions produce either:

```
True
False
```

---

# 1. Boolean Values

Python has two Boolean values:

```
True
False
```

Example:

```
cpu = 70

print(cpu > 50)
```

Output:

```
True
```

Because:

```
70 > 50
```

is true.

Another example:

```
cpu = 30

print(cpu > 50)
```

Output:

```
False
```

---

# 2. Boolean Expression

A comparison such as:

```
cpu > 80
```

is called a **Boolean expression** because its result is either `True` or `False`.

Example:

```
cpu = 90

result = cpu > 80

print(result)
```

Output:

```
True
```

You can therefore think of it as:

```
CPU value
   ↓
comparison
   ↓
True / False
```

---

# 3. `and`

## Meaning

`and` means:

> **Both conditions must be True.**

Example:

```
cpu = 70
memory = 60

if cpu > 50 and memory > 50:
    print("Both resources are above 50%")
```

Evaluation:

```
cpu > 50       → True
memory > 50    → True

True and True  → True
```

Output:

```
Both resources are above 50%
```

---

## `and` Truth Table

|Condition 1|Condition 2|Result|
|---|---|---|
|True|True|True|
|True|False|False|
|False|True|False|
|False|False|False|

### Easy rule

```
AND = BOTH must be TRUE
```

---

# 4. Real-Time Platform Engineering Example — `and`

Suppose you want to generate an alert **only when both CPU and memory are high**.

```
cpu = 90
memory = 92

if cpu > 85 and memory > 85:
    print("ALERT: CPU and memory are high")
```

Both conditions are true:

```
90 > 85 → True
92 > 85 → True

True and True → True
```

Therefore:

```
ALERT: CPU and memory are high
```

If:

```
cpu = 90
memory = 40
```

then:

```
90 > 85 → True
40 > 85 → False

True and False → False
```

No alert is generated.

---

# 5. `or`

## Meaning

`or` means:

> **At least one condition must be True.**

Example:

```
cpu = 70
memory = 30

if cpu > 50 or memory > 50:
    print("Server utilisation is medium or higher")
```

Evaluation:

```
cpu > 50       → True
memory > 50    → False

True or False  → True
```

Therefore the message is printed.

---

# 6. `or` Truth Table

|Condition 1|Condition 2|Result|
|---|---|---|
|True|True|True|
|True|False|True|
|False|True|True|
|False|False|False|

### Easy rule

```
OR = AT LEAST ONE must be TRUE
```

---

# 7. Real-Time Platform Engineering Example — `or`

Suppose you want an alert if **either CPU or RAM becomes too high**.

```
cpu = 90
memory = 40

if cpu > 85 or memory > 85:
    print("ALERT: Server resource usage is high")
```

Evaluation:

```
CPU    90 > 85 → True
Memory 40 > 85 → False

True or False → True
```

The alert is generated because CPU is high.

This is different from `and`.

### `and`

```
if cpu > 85 and memory > 85:
```

Both must be high.

### `or`

```
if cpu > 85 or memory > 85:
```

Either one being high is enough.

---

# 8. `not`

## Meaning

`not` reverses a Boolean value.

```
True  → False
False → True
```

Example:

```
server_down = False

if not server_down:
    print("Server is available")
```

Since:

```
server_down = False
```

then:

```
not False → True
```

Therefore:

```
Server is available
```

---

# 9. `not` Truth Table

|Value|`not` value|
|---|---|
|True|False|
|False|True|

### Easy rule

```
NOT = reverse the result
```

---

# 10. Real-Time Example — Server Status

```
server_down = False

if not server_down:
    print("Server is available")
```

Here:

```
server_down
     ↓
   False
     ↓
   not
     ↓
   True
```

So the `if` executes.

---

# 11. Combining Boolean Operators

You can combine them.

Example:

```
cpu = 90
memory = 70

if cpu > 85 or memory > 85:
    print("High resource usage")
```

You can also create more complex logic:

```
cpu = 90
memory = 90
disk = 70

if (cpu > 85 and memory > 85) or disk > 90:
    print("Server requires attention")
```

Here Python evaluates:

```
CPU > 85       → True
Memory > 85    → True

True and True  → True

Disk > 90      → False

True or False  → True
```

---

# 12. Parentheses

Parentheses can make Boolean logic easier to understand.

```
if (cpu > 80 and memory > 80) or disk > 90:
    print("Alert")
```

Think of it as two groups:

```
Group 1:
CPU > 80 AND Memory > 80

OR

Group 2:
Disk > 90
```

---

# 13. Your Server Monitoring Example

You already learned `psutil`, so Boolean logic can now be combined with it.

```
import psutil

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()

if cpu > 85 or memory.percent > 85:
    print("Server utilisation: HIGH")

elif cpu > 50 or memory.percent > 50:
    print("Server utilisation: MEDIUM")

else:
    print("Server utilisation: LOW")
```

Here you are combining the things you have already learned:

```
psutil
  ↓
Get CPU/RAM
  ↓
Boolean logic
  ↓
if / elif / else
  ↓
Server classification
```

---

# 14. `and` vs `or` — Very Important

Consider:

```
cpu = 90
memory = 40
```

### Using `and`

```
if cpu > 85 and memory > 85:
    print("High")
```

Result:

```
90 > 85 → True
40 > 85 → False

True AND False → False
```

No output.

### Using `or`

```
if cpu > 85 or memory > 85:
    print("High")
```

Result:

```
90 > 85 → True
40 > 85 → False

True OR False → True
```

Output:

```
High
```

This difference is extremely important in monitoring and alerting.

---

# 15. Simple Memory Trick

Remember:

```
AND
 ↓
Both

OR
 ↓
Any one

NOT
 ↓
Reverse
```

Or:

```
and → BOTH
or  → ANY
not → OPPOSITE
```

---

# 16. Important Platform Engineering Use Cases

Boolean logic will eventually be used for:

### Server monitoring

```
if cpu > 80 or memory.percent > 80:
```

### Disk monitoring

```
if disk.percent > 90:
```

### Service monitoring

```
if service_running and port_open:
```

### Deployment checks

```
if tests_passed and build_successful:
```

### Health checks

```
if api_up and database_up:
```

### Alert conditions

```
if cpu_high or memory_high or disk_high:
```

These are the kinds of situations where Boolean logic becomes useful in actual automation.

---

# 17. What You Need to Remember for Your Notes

```
BOOLEAN LOGIC
│
├── True / False
│
├── and
│   └── Both conditions must be True
│
├── or
│   └── At least one condition must be True
│
└── not
    └── Reverses True/False
```

### Basic syntax

```
if condition1 and condition2:
    ...
```

```
if condition1 or condition2:
    ...
```

```
if not condition:
    ...
```

### Core examples

```
if cpu > 80 and memory > 80:
    print("Both are high")
```

```
if cpu > 80 or memory > 80:
    print("At least one is high")
```

```
if not server_down:
    print("Server is available")
```

**For our practice, don't move to loops yet.** First practice `and`, `or`, and `not` using CPU, RAM, disk, service status, and port status.