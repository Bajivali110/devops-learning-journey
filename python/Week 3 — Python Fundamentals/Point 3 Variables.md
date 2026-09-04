
## What is a Variable?

A variable is a **name that refers to a value**.

```
server_name = "web01"
server_port = 22
```

Here:

```
server_name → "web01"
server_port → 22
```

---

## Creating Variables

Python does not require you to declare the type.

```
name = "Baji"
age = 25
```

---

## Printing Variables

```
server_name = "web01"

print(server_name)
```

Output:

```
web01
```

---

## Reassigning Variables

A variable can be assigned a new value.

```
status = "running"

status = "stopped"

print(status)
```

Output:

```
stopped
```

---

## Variable Naming

Use meaningful names:

```
server_name = "web01"
cpu_usage = 75
memory_usage = 60
disk_usage = 80
```

Python convention is **snake_case**:

```
server_name
cpu_usage
disk_usage
```

### Rules

- Can contain letters, numbers, and `_`
- Cannot start with a number
- Cannot contain spaces
- Cannot use `-`
- Case-sensitive
- Cannot use Python keywords

Valid:

```
server1 = "web01"
server_name = "web01"
```

Invalid:

```
1server = "web01"
server-name = "web01"
server name = "web01"
```

---

## Case Sensitive

These are different variables:

```
name = "Baji"
Name = "Admin"
```

---

## Multiple Assignment

```
server1, server2, server3 = "web01", "web02", "web03"
```

Same value:

```
server1 = server2 = server3 = "running"
```

---

## Variable Calculations

```
disk_total = 500
disk_used = 320

disk_free = disk_total - disk_used

print(disk_free)
```

Output:

```
180
```

---

## Assignment vs Comparison

### `=`

Assignment:

```
status = "running"
```

### `==`

Comparison:

```
status == "running"
```

Example:

```
status = "running"

print(status == "running")
```

Output:

```
True
```

---

## Shorthand Assignment

```
count = 10

count += 1
count -= 1
count *= 2
```

Examples:

```
count += 1  → count = count + 1
count -= 1  → count = count - 1
count *= 2  → count = count * 2
```

---

## Check Variable Type

```
cpu_usage = 75

print(type(cpu_usage))
```

Output:

```
<class 'int'>
```

We'll study data types in the next point.

---

## Constants Convention

Python commonly uses uppercase names for values that should not normally change:

```
MAX_RETRIES = 3
DEFAULT_PORT = 22
TIMEOUT_SECONDS = 30
```

This is a **convention**, not a restriction.

---

## Production Example

```
server_name = "web01"
server_ip = "192.168.1.10"
ssh_port = 22

cpu_usage = 75
memory_usage = 60
disk_usage = 80
```

Meaningful variable names make automation code easier to understand and maintain.

---

## Key Points

```
Variable = name referring to a value

=   → assignment
==  → comparison

Use meaningful names.
Use snake_case.
Python variables are case-sensitive.
Variables can be reassigned.
Python is dynamically typed.
```

### Most important examples

```
server_name = "web01"
cpu_usage = 75

cpu_usage += 5

print(server_name)
print(cpu_usage)
```

**Point 3 — Variables: Complete ✅**

