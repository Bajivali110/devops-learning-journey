# Week 4 — Point 3: `else`

## 1. What is `else`?

`else` is used when **none of the previous conditions are true**.

Think of it as:

> **If the condition is true → do this. Otherwise → do that.**

Basic syntax:

```
if condition:
    statement
else:
    statement
```

---

# 2. Simple Example

```
cpu = 40

if cpu > 80:
    print("High CPU")
else:
    print("CPU is normal")
```

Python checks:

```
40 > 80
   ↓
False
   ↓
else
   ↓
CPU is normal
```

Output:

```
CPU is normal
```

If:

```
cpu = 90
```

then:

```
90 > 80
   ↓
True
   ↓
High CPU
```

The `else` part is not executed.

---

# 3. `else` with `if` and `elif`

This is the most common pattern:

```
cpu = 70

if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("HEALTHY")
```

Python checks from top to bottom:

```
CPU = 70

70 >= 90 → False
       ↓
70 >= 80 → False
       ↓
else
       ↓
HEALTHY
```

---

# 4. Real-Time Platform Engineering Example — CPU

This is directly related to the server-monitoring project you are building.

```
import psutil

cpu = psutil.cpu_percent(interval=1)

if cpu >= 90:
    print("CRITICAL: CPU usage is very high")
elif cpu >= 80:
    print("WARNING: CPU usage is high")
else:
    print("CPU usage is normal")
```

Suppose your server reports:

```
CPU = 92%
```

Result:

```
CRITICAL: CPU usage is very high
```

Suppose:

```
CPU = 85%
```

Result:

```
WARNING: CPU usage is high
```

Suppose:

```
CPU = 35%
```

Result:

```
CPU usage is normal
```

---

# 5. Real-Time Example — Disk

Your previous disk output was:

```
Usage: 52.3%
```

We can make a decision based on that:

```
import psutil

disk = psutil.disk_usage("/")

if disk.percent >= 90:
    print("CRITICAL: Disk almost full")
elif disk.percent >= 80:
    print("WARNING: Disk usage is high")
else:
    print("Disk usage is normal")
```

For your current server:

```
52.3%
```

Python evaluates:

```
52.3 >= 90 → False
52.3 >= 80 → False
             ↓
           else
             ↓
Disk usage is normal
```

---

# 6. Real-Time Example — RAM

```
import psutil

memory = psutil.virtual_memory()

if memory.percent >= 90:
    print("CRITICAL: RAM usage is very high")
elif memory.percent >= 80:
    print("WARNING: RAM usage is high")
else:
    print("RAM usage is normal")
```

If RAM is:

```
20%
```

Output:

```
RAM usage is normal
```

If RAM is:

```
85%
```

Output:

```
WARNING: RAM usage is high
```

If RAM is:

```
95%
```

Output:

```
CRITICAL: RAM usage is very high
```

---

# 7. `else` Has No Condition

This is important.

Correct:

```
if cpu > 80:
    print("High")
else:
    print("Normal")
```

Incorrect:

```
else cpu <= 80:
```

❌ You don't put a condition after `else`.

Why?

Because `else` means:

> **Everything that didn't match the previous conditions.**

---

# 8. `else` Is the Final Option

You can think of it like this:

```
if
 ↓
Try condition 1
 ↓
elif
 ↓
Try condition 2
 ↓
elif
 ↓
Try condition 3
 ↓
else
 ↓
Nothing above was True
```

Example:

```
status = "STOPPED"

if status == "RUNNING":
    print("Application is running")
elif status == "FAILED":
    print("Application failed")
else:
    print("Application is in another state")
```

Here `STOPPED` doesn't match `RUNNING` or `FAILED`, so `else` executes.

---

# 9. `else` Is Optional

You can write:

```
if cpu > 80:
    print("High CPU")
```

No `else` is required.

But if you want something to happen when the condition is false:

```
if cpu > 80:
    print("High CPU")
else:
    print("CPU is normal")
```

---

# 10. `else` with Multiple Conditions

You can have many `elif`s but only one final `else`.

```
cpu = 45

if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
elif cpu >= 50:
    print("MEDIUM")
else:
    print("LOW")
```

The structure is:

```
if
elif
elif
else
```

---

# 11. Very Important: `else` Does NOT Mean "False" Only

For a simple `if`:

```
if cpu > 80:
    print("High")
else:
    print("Normal")
```

yes, `else` handles the false case.

But with multiple conditions:

```
if cpu >= 90:
    print("Critical")
elif cpu >= 80:
    print("Warning")
else:
    print("Normal")
```

`else` means:

> **None of the conditions above were true.**

For example, with CPU = `75`:

```
75 >= 90 → False
75 >= 80 → False
             ↓
           else
```

---

# 12. `if` + `elif` + `else` in Server Monitoring

This is a pattern you should understand very well:

```
import psutil

cpu = psutil.cpu_percent(interval=1)

if cpu >= 90:
    status = "CRITICAL"
elif cpu >= 80:
    status = "WARNING"
else:
    status = "HEALTHY"

print("CPU:", cpu, "%")
print("Status:", status)
```

Example output:

```
CPU: 45.0 %
Status: HEALTHY
```

Another server:

```
CPU: 83.0 %
Status: WARNING
```

Another:

```
CPU: 94.0 %
Status: CRITICAL
```

This is much closer to how you'll eventually write **server-health automation**.

---

# 13. `else` with `break`

You'll study `break` later, but here's a useful preview.

```
while True:

    cpu = psutil.cpu_percent(interval=1)

    if cpu >= 90:
        print("Critical CPU detected")
        break
    else:
        print("CPU is normal")
```

Here:

```
CPU check
   ↓
Is CPU >= 90?
   ↓
YES → print → break
   ↓
NO
   ↓
print normal
   ↓
continue loop
```

Don't focus on `while` or `break` yet. We'll cover them separately.

---

# 14. Common Mistake

### Wrong:

```
cpu = 50

if cpu > 80:
print("High")
else:
print("Normal")
```

❌ Indentation is missing.

### Correct:

```
cpu = 50

if cpu > 80:
    print("High")
else:
    print("Normal")
```

---

# 15. Another Common Mistake

Don't put a condition after `else`.

❌ Wrong:

```
if cpu > 80:
    print("High")
else cpu <= 80:
    print("Normal")
```

✅ Correct:

```
if cpu > 80:
    print("High")
else:
    print("Normal")
```

---

# 16. Difference Between `if`, `elif`, and `else`

|Keyword|Purpose|
|---|---|
|`if`|Check the first condition|
|`elif`|Check another condition if previous condition failed|
|`else`|Run when all previous conditions failed|

Example:

```
if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("HEALTHY")
```

Mental model:

```
             CPU
              ↓
        Is CPU >= 90?
          /       \
        YES        NO
        ↓           ↓
    CRITICAL   Is CPU >= 80?
                  /      \
                YES       NO
                ↓          ↓
             WARNING     HEALTHY
```

---

# 17. What You Should Remember

The most important syntax:

```
if condition:
    # action

elif another_condition:
    # action

else:
    # default action
```

And the most important rule:

> **Python checks from top to bottom and executes only the first matching branch.**

For Platform Engineering, remember this pattern:

```
Metric
  ↓
if      → Critical?
  ↓
elif    → Warning?
  ↓
else    → Healthy/default
```

You've now covered:

```
✓ if
✓ elif
✓ else
```

### Next point in your Week 4 roadmap: `match`

`match` is Python's pattern-matching mechanism and is especially useful when you have **many discrete values to handle**, such as server states, commands, or application statuses.