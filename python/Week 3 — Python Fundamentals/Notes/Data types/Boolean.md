
## What is Boolean?

Boolean represents one of two values:

```
True
False
```

Example:

```
server_running = True
```

---

## Check Boolean Type

```
server_running = True

print(type(server_running))
```

Output:

```
<class 'bool'>
```

---

## Boolean From Comparison

Comparisons return `True` or `False`.

```
cpu_usage = 85

print(cpu_usage > 80)
```

Output:

```
True
```

Common comparison operators:

|Operator|Meaning|
|---|---|
|`==`|Equal|
|`!=`|Not equal|
|`>`|Greater than|
|`<`|Less than|
|`>=`|Greater than or equal|
|`<=`|Less than or equal|

---

## Boolean Variables

Useful naming:

```
is_running = True
is_available = True
backup_completed = False
disk_full = False
```

For automation, Boolean variables commonly represent **status/state**.

---

## `=` vs `==`

### Assignment

```
status = "running"
```

`=` assigns a value.

### Comparison

```
status == "running"
```

`==` checks whether two values are equal.

---

## `and`

Both conditions must be `True`.

```
server_running = True
ssh_available = True

server_operational = server_running and ssh_available
```

Result:

```
True
```

---

## `or`

At least one condition must be `True`.

```
server_running = False
backup_available = True

result = server_running or backup_available
```

Result:

```
True
```

---

## `not`

Reverses a Boolean value.

```
server_running = True

print(not server_running)
```

Output:

```
False
```

---

## `bool()`

`bool()` converts a value to Boolean.

```
print(bool(1))       # True
print(bool(0))       # False

print(bool("hello")) # True
print(bool(""))      # False
```

Empty values are generally considered `False`.

---

## Production Example

```
server_running = True
ssh_available = True

server_operational = server_running and ssh_available

print(server_operational)
```

This can represent:

```
Server running + SSH available
            ↓
      Server operational
```

---

## Key Points

```
bool has two values:

True
False

Comparison operations return Boolean values.

=   → assignment
==  → comparison

and → all conditions must be True
or  → at least one condition must be True
not → reverses True/False

bool() → converts a value to Boolean
```

### Important Example

```
cpu_usage = 85
cpu_threshold = 80

high_cpu = cpu_usage > cpu_threshold

print(high_cpu)
```

Output:

```
True
```

**Boolean (`bool`) — Complete ✅**