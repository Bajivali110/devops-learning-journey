
# Python Week 4 — `continue`

## 1. What is `continue`?

`continue` is a Python loop-control statement.

It means:

> **Skip the current iteration and continue with the next iteration of the loop.**

The loop **does not stop**.

### Remember

```
break     → STOP the entire loop
continue  → SKIP current iteration
```

---

## 2. Basic Syntax

```
for item in collection:

    if condition:
        continue

    # code to process the item
```

The `if` condition decides **when `continue` should happen**.

---

## 3. Simple Example

```
servers = ["web01", "web02", "web03", "web04"]

for server in servers:

    if server == "web03":
        continue

    print("Checking:", server)
```

Output:

```
Checking: web01
Checking: web02
Checking: web04
```

`web03` is skipped.

---

## 4. How It Works

Python processes the list one item at a time:

```
web01
  ↓
condition false
  ↓
process web01

web02
  ↓
condition false
  ↓
process web02

web03
  ↓
condition true
  ↓
continue
  ↓
SKIP web03

web04
  ↓
condition false
  ↓
process web04
```

The important point is:

**`continue` only skips the current iteration.**

---

# 5. Why Do We Need `if`?

This is important.

If you write:

```
for server in servers:
    continue
```

Python will skip **every server**.

There is no condition telling Python when it should process something.

That's why we normally use:

```
if condition:
    continue
```

For example:

```
if server == "web03":
    continue
```

This means:

> If the current server is `web03`, skip it.

---

# 6. Real-Time Platform Engineering Example

Suppose you are checking several servers, but some servers are under maintenance.

You don't want to perform the normal operation on those servers.

Conceptually:

```
web01 → normal → process
web02 → maintenance → skip
web03 → normal → process
web04 → normal → process
```

Example:

```
servers = [
    {"name": "web01", "status": "active"},
    {"name": "web02", "status": "maintenance"},
    {"name": "web03", "status": "active"},
    {"name": "web04", "status": "active"}
]

for server in servers:

    if server["status"] == "maintenance":
        continue

    print("Processing:", server["name"])
```

Output:

```
Processing: web01
Processing: web03
Processing: web04
```

Here, we **didn't need to hard-code `web02`**.

The script checks the server's status and decides whether to skip it.

---

# 7. `continue` vs `break`

This is the most important comparison.

### `break`

```
web01 → process
web02 → process
web03 → BREAK
         ↓
       STOP
```

Nothing after `web03` is processed.

### `continue`

```
web01 → process
web02 → CONTINUE
         ↓
       SKIP
         ↓
web03 → process
web04 → process
```

The loop keeps running.

---

# 8. `continue` With CPU Monitoring

Since you already learned `psutil`, here's a useful example.

Suppose you only want to process servers whose CPU usage is **below 80%**.

```
servers = ["web01", "web02", "web03"]

cpu_usage = {
    "web01": 45,
    "web02": 92,
    "web03": 60
}

for server in servers:

    if cpu_usage[server] > 80:
        continue

    print("Processing:", server)
```

Output:

```
Processing: web01
Processing: web03
```

`web02` is skipped because its CPU is 92%.

The logic is:

```
web01 → 45% → process
web02 → 92% → skip
web03 → 60% → process
```

---

# 9. General Pattern

You will frequently see this pattern:

```
for item in items:

    if item_should_be_skipped:
        continue

    process(item)
```

Think of it as:

```
Take item
   ↓
Should I skip it?
   ↓
 Yes ──→ continue ──→ next item
   │
  No
   ↓
Process item
```

---

# 10. Platform Engineering Use Cases

`continue` can be useful when:

### Maintenance servers

```
maintenance → skip
active → process
```

### Unhealthy servers

```
unhealthy → skip
healthy → process
```

### Disabled services

```
disabled → skip
enabled → process
```

### Invalid configuration

```
invalid → skip
valid → process
```

### Excluded files

```
excluded file → skip
required file → process
```

### Already processed resources

```
already processed → skip
new resource → process
```

---

# 11. Important Rules

### Rule 1 — `continue` must be inside a loop

```
for item in items:
    continue
```

### Rule 2 — Usually use it with a condition

```
for item in items:
    if condition:
        continue
```

### Rule 3 — It skips only the current iteration

It does **not** terminate the loop.

### Rule 4 — The loop continues with the next item

```
item 1 → process
item 2 → skip
item 3 → process
item 4 → process
```

---

# 12. One-Line Definition

> **`continue` skips the current iteration of a loop and immediately moves to the next iteration.**

### Remember

```
for       → repeat for each item
if        → check a condition
continue  → skip this item
```

### Your Week 4 progress

```
✓ if
✓ elif
✓ else
✓ match
✓ Boolean logic
✓ for loop
✓ break
✓ continue
```

**Next point: `range()`**.