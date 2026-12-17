
# Python Week 4 — `match` Statement

## 1. What is `match`?

`match` is used to **compare one value against multiple possible values/patterns**.

Simple way to remember:

> **`match` asks: "What is this value?"**

Example:

```
status = "running"

match status:
    case "running":
        print("Application is running")
    case "stopped":
        print("Application is stopped")
    case "failed":
        print("Application failed")
```

Output:

```
Application is running
```

---

# 2. `match` and `case`

`match` and `case` work together.

Basic syntax:

```
match value:
    case value1:
        statement
    case value2:
        statement
```

For example:

```
status = "stopped"

match status:
    case "running":
        print("Running")
    case "stopped":
        print("Stopped")
```

Python checks the value of `status` against each `case`.

---

# 3. How Python Processes It

Suppose:

```
status = "failed"
```

Code:

```
match status:
    case "running":
        print("Running")
    case "stopped":
        print("Stopped")
    case "failed":
        print("Failed")
```

Python checks:

```
status = "failed"

case "running" → False
        ↓
case "stopped" → False
        ↓
case "failed"  → True
        ↓
print("Failed")
```

Output:

```
Failed
```

Once Python finds a matching `case`, it executes that case.

---

# 4. Why `match` is Useful

Suppose you have a server/application with different states:

```
running
stopped
failed
restarting
unknown
```

You can handle them clearly:

```
status = "restarting"

match status:
    case "running":
        print("Service is healthy")

    case "stopped":
        print("Service is stopped")

    case "failed":
        print("Service failed")

    case "restarting":
        print("Service is restarting")
```

This type of logic is useful in automation and Platform Engineering scripts.

---

# 5. `case _` — Default Case

`case _` is very important.

It means:

> **If none of the previous cases match, execute this.**

Example:

```
status = "unknown"

match status:
    case "running":
        print("Service is running")

    case "stopped":
        print("Service is stopped")

    case "failed":
        print("Service failed")

    case _:
        print("Unknown status")
```

Output:

```
Unknown status
```

Think of:

```
case _:
```

as the **default/fallback case**.

---

# 6. Real-Time Platform Engineering Example

Suppose your monitoring script gets a service status.

```
service_status = "running"

match service_status:
    case "running":
        print("Service is healthy")

    case "stopped":
        print("Service is stopped")

    case "failed":
        print("ALERT: Service failed")

    case _:
        print("Unknown service status")
```

This could later become part of a larger automation:

```
Service status
      ↓
   match
      ↓
┌─────┼────────┬─────────┐
↓     ↓        ↓         ↓
run  stop    failed    unknown
↓     ↓        ↓         ↓
OK   Alert    Alert    Alert
```

---

# 7. `match` With Numbers

`match` can also compare numbers.

```
choice = 2

match choice:
    case 1:
        print("Start server")

    case 2:
        print("Stop server")

    case 3:
        print("Restart server")

    case _:
        print("Invalid choice")
```

Output:

```
Stop server
```

---

# 8. Real-Time Example — HTTP Status

A monitoring script may receive an HTTP status code.

```
status_code = 404

match status_code:
    case 200:
        print("Request successful")

    case 404:
        print("Page not found")

    case 500:
        print("Server error")

    case _:
        print("Other status code")
```

Output:

```
Page not found
```

---

# 9. Real-Time Example — Environment

Deployment automation often works with environments.

```
environment = "production"

match environment:
    case "development":
        print("Development environment")

    case "testing":
        print("Testing environment")

    case "staging":
        print("Staging environment")

    case "production":
        print("Production environment")

    case _:
        print("Unknown environment")
```

This is a good Platform Engineering example because the action can depend on the environment.

---

# 10. Multiple Values in One `case`

You can handle multiple possible values with `|`.

```
status = "error"

match status:
    case "error" | "failed":
        print("Something went wrong")

    case "running":
        print("Service is healthy")

    case "stopped":
        print("Service is stopped")

    case _:
        print("Unknown status")
```

Here:

```
case "error" | "failed":
```

means:

```
error OR failed
```

Both will execute the same block.

---

# 11. `match` vs `if/elif`

You can solve many value-comparison problems using `if/elif`.

### Using `if/elif`

```
status = "running"

if status == "running":
    print("Running")
elif status == "stopped":
    print("Stopped")
elif status == "failed":
    print("Failed")
else:
    print("Unknown")
```

### Using `match`

```
status = "running"

match status:
    case "running":
        print("Running")
    case "stopped":
        print("Stopped")
    case "failed":
        print("Failed")
    case _:
        print("Unknown")
```

For **many exact possible values**, `match` can make the code easier to read.

---

# 12. Important Difference

Don't confuse these two.

### `if`

Good for **conditions**:

```
if cpu > 80:
    print("High CPU")
```

Here we're asking:

> Is CPU greater than 80?

### `match`

Good for **matching values**:

```
match status:
    case "running":
        print("Running")
```

Here we're asking:

> Is the status `"running"`?

So remember:

```
if     → condition
match  → value/pattern
```

---

# 13. Indentation in `match`

This connects with the indentation concept we just discussed.

```
match status:
    case "running":
        print("Running")
```

There are three levels:

```
0 spaces  → match
4 spaces  → case
8 spaces  → print
```

Why?

```
match
└── case
    └── print
```

Each nested block moves one indentation level deeper.

---

# 14. `case` Must Belong to `match`

Correct:

```
match status:
    case "running":
        print("Running")
```

Incorrect:

```
case "running":
    print("Running")
```

A `case` cannot exist independently. It belongs to a `match` statement.

---

# 15. `match` Requires Python 3.10+

`match`/`case` was introduced in Python 3.10.

You are using Python 3.12.3 on your Linux server, so this feature is available.

Check:

```
python3 --version
```

---

# 16. A Practical Server Automation Pattern

Eventually, your Python scripts may have logic like:

```
status = "failed"

match status:
    case "running":
        print("Service OK")

    case "stopped":
        print("Start the service")

    case "failed":
        print("Investigate the service")

    case "restarting":
        print("Wait for restart")

    case _:
        print("Unknown state")
```

The important point is that **`match` itself doesn't start or restart anything**. It only decides which block of Python code should execute. You would later put actual automation commands/functions inside those blocks.

---

# 17. Important Rules to Remember

### Rule 1 — `match` takes the value

```
match status:
```

### Rule 2 — `case` defines what you're looking for

```
case "running":
```

### Rule 3 — Code under the case must be indented

```
case "running":
    print("Running")
```

### Rule 4 — Multiple cases are allowed

```
match status:
    case "running":
        ...
    case "stopped":
        ...
    case "failed":
        ...
```

### Rule 5 — `_` catches everything else

```
case _:
    print("Unknown")
```

---

# 18. What to Practice Now

Create:

```
match.py
```

Put this in it:

```
service_status = "running"

match service_status:
    case "running":
        print("Service is running")

    case "stopped":
        print("Service is stopped")

    case "failed":
        print("Service has failed")

    case _:
        print("Unknown service status")
```

Run:

```
python3 match.py
```

Then change:

```
service_status = "running"
```

to:

```
"stopped"
"failed"
"restarting"
```

and observe the output.

### Your notes in one line

```
match value → compare against cases → first matching case executes → case _ handles unmatched values
```

Once you are comfortable with this, **the next topic is Boolean Logic: `and`, `or`, `not`**.