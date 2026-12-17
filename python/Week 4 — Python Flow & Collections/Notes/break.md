# Python Week 4 — `break`

## 1. What is `break`?

`break` is used to **stop a loop immediately** when a particular condition is satisfied.

Simple meaning:

> **`break` = stop the current loop and come out of it.**

---

## 2. Why do we need `break`?

Normally, a loop processes **all items**.

For example, imagine checking 5 servers:

```
web01
web02
web03
web04
web05
```

If you find what you need at `web03`, there is no reason to continue checking:

```
web01 → check
web02 → check
web03 → FOUND
         ↓
       STOP
```

This is where `break` is useful.

---

# 3. Basic Syntax

```
for item in collection:
    if condition:
        break
```

The important structure is:

```
for
 ↓
repeat
 ↓
if
 ↓
condition is True?
 ↓
break
 ↓
stop loop
```

---

# 4. Simple Example

```
servers = ["web01", "web02", "web03", "web04"]

for server in servers:
    print("Checking:", server)

    if server == "web03":
        break
```

Output:

```
Checking: web01
Checking: web02
Checking: web03
```

`web04` is not processed because the loop stopped when it reached `web03`.

---

# 5. How Python Executes It

Given:

```
servers = ["web01", "web02", "web03", "web04"]
```

Python does:

```
server = web01
    ↓
condition: web01 == web03
    ↓
False
    ↓
continue loop

server = web02
    ↓
condition: web02 == web03
    ↓
False
    ↓
continue loop

server = web03
    ↓
condition: web03 == web03
    ↓
True
    ↓
break
    ↓
STOP LOOP
```

So `web04` is never reached.

---

# 6. `break` Only Stops the Loop

This is important.

Consider:

```
servers = ["web01", "web02", "web03"]

for server in servers:
    print("Checking:", server)

    if server == "web02":
        break

print("Script continues")
```

Output:

```
Checking: web01
Checking: web02
Script continues
```

The loop stops, but the **Python program itself does not necessarily stop**.

Execution continues with the statement after the loop.

---

# 7. Real Platform Engineering Example

Suppose you have several servers and your automation needs to find the **first server that is available**.

Conceptually:

```
Check web01
   ↓
Available?
   ↓ No
Check web02
   ↓
Available?
   ↓ No
Check web03
   ↓
Available?
   ↓ Yes
STOP
```

A simplified Python example:

```
servers = ["web01", "web02", "web03", "web04"]

for server in servers:
    print("Checking:", server)

    if server == "web03":
        print("Available server found:", server)
        break
```

Output:

```
Checking: web01
Checking: web02
Checking: web03
Available server found: web03
```

In a real system, the condition would not normally be:

```
server == "web03"
```

Instead, you might check something such as:

```
Is server reachable?
Is service running?
Is port open?
Is server healthy?
Is deployment successful?
```

Then use `break` when the required server is found.

---

# 8. `break` With `psutil`

Since you have already practiced `psutil`, consider this example:

```
import psutil

for i in range(10):
    cpu = psutil.cpu_percent(interval=1)

    print("CPU:", cpu)

    if cpu > 80:
        print("High CPU detected")
        break
```

The loop normally has the possibility of running 10 times.

But if CPU goes above 80%:

```
CPU → 45%
CPU → 52%
CPU → 61%
CPU → 87%
       ↓
High CPU detected
       ↓
     break
       ↓
Loop stops
```

This is a useful monitoring pattern.

---

# 9. `break` vs `continue`

Don't confuse these two.

### `break`

**Stops the entire loop.**

```
item 1 → process
item 2 → process
item 3 → BREAK
         ↓
       STOP
```

### `continue`

**Skips the current iteration and moves to the next item.**

```
item 1 → process
item 2 → skip
item 3 → process
item 4 → process
```

So remember:

```
break    → STOP LOOP
continue → SKIP CURRENT ITERATION
```

We will study `continue` separately.

---

# 10. `break` With `if`

Most commonly, you'll see:

```
for server in servers:

    if condition:
        break
```

Why?

Because you normally don't want to stop the loop immediately.

You want to stop it **when something happens**.

Example:

```
for server in servers:
    if server_is_available:
        break
```

Meaning:

> Keep checking until an available server is found; then stop.

---

# 11. Multiple Conditions

`break` can also be used with Boolean logic.

```
for server in servers:

    if cpu > 80 or memory > 80:
        print("Resource limit reached")
        break
```

Here the loop stops if **CPU OR memory** becomes high.

---

# 12. Nested Loops

`break` becomes more important when you have nested loops.

Example:

```
for server in servers:
    for service in services:

        if service == "postgresql":
            break
```

Here, `break` stops the **nearest/current loop**, not automatically every outer loop.

This is something you'll need to understand later when we reach nested structures.

---

# 13. Production Use Cases

As a Platform Engineer, you may use `break` when:

### Finding an available server

```
Check server → available → stop
```

### Searching for a configuration

```
Read files → configuration found → stop
```

### Checking services

```
Check services → required service found → stop
```

### Monitoring

```
Monitor → threshold reached → stop
```

### Deployment automation

```
Check deployment targets → suitable target found → stop
```

### Searching logs

```
Read log entries → critical error found → stop
```

The underlying idea is always the same:

> **Once continuing the loop is no longer useful, stop it.**

---

# 14. Important Rules

### Rule 1

`break` must be inside a loop.

```
for item in items:
    break
```

### Rule 2

It is commonly controlled by an `if`.

```
for item in items:
    if condition:
        break
```

### Rule 3

`break` stops the loop immediately.

### Rule 4

Code after the loop can still execute.

### Rule 5

In nested loops, `break` normally stops the **nearest loop containing it**.

---

# 15. One-Line Definition for Your Notes

> **`break` is a control statement used to immediately terminate the current loop when a specified condition is met.**

### Remember it like this:

```
for      → repeat
if       → check
break    → STOP
```

**Practice this concept with the `psutil` CPU example first. After that, the next point is `continue`.**