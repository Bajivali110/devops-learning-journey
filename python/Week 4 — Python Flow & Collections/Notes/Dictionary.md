# Python Notes — `if` / `else` Conditions with Dictionary Data

This is the point we are currently practicing:

```
if details["user_name"] == "user1":
    print("server running using admin credentials")
else:
    print("server was running not a admin user")
```

The important concepts here are:

1. Dictionary
2. Dictionary key access
3. `if`
4. Comparison `==`
5. Boolean result (`True` / `False`)
6. `else`
7. Indentation

Let's understand them properly.

---

## 1. Dictionary

First, we have:

```
details = {
    "hostname": "dbserver",
    "server_ip": "192.168.1.3",
    "port": "7878",
    "user_name": "user1",
    "domain": "LOCAL"
}
```

The dictionary contains **key-value pairs**:

```
Key          Value
--------------------------
hostname     dbserver
server_ip    192.168.1.3
port         7878
user_name    user1
domain       LOCAL
```

---

# 2. Accessing a Dictionary Value

This:

```
details["user_name"]
```

means:

> Go to the `details` dictionary and retrieve the value belonging to the `"user_name"` key.

The result is:

```
user1
```

So:

```
print(details["user_name"])
```

produces:

```
user1
```

---

# 3. What Does `==` Mean?

This is extremely important.

```
==
```

means:

> **Compare two values and check whether they are equal.**

Example:

```
if details["user_name"] == "user1":
```

Python first gets:

```
details["user_name"]
```

which gives:

```
"user1"
```

Then it compares:

```
"user1" == "user1"
```

The result is:

```
True
```

---

## `=` vs `==`

Don't confuse these.

### `=`

Assignment:

```
user = "user1"
```

Means:

> Put `"user1"` into the variable `user`.

### `==`

Comparison:

```
user == "user1"
```

Means:

> Is the value of `user` equal to `"user1"`?

So:

```
=   → assign
==  → compare
```

---

# 4. What is `if`?

`if` allows Python to make a decision.

Basic structure:

```
if condition:
    statement
```

Example:

```
cpu = 90

if cpu > 80:
    print("High CPU")
```

Python checks:

```
Is CPU greater than 80?
```

If yes → execute the indented code.

---

# 5. Your Example

Your code:

```
if details["user_name"] == "user1":
    print("server running using admin credentials")
```

Python evaluates:

```
details["user_name"] == "user1"
```

The dictionary contains:

```
"user_name": "user1"
```

Therefore:

```
"user1" == "user1"
```

Result:

```
True
```

So Python executes:

```
print("server running using admin credentials")
```

---

# 6. What Happens When the Condition is False?

Suppose the dictionary changes:

```
details = {
    "hostname": "dbserver",
    "server_ip": "192.168.1.3",
    "port": "7878",
    "user_name": "user2",
    "domain": "LOCAL"
}
```

Now:

```
details["user_name"]
```

returns:

```
user2
```

The condition becomes:

```
"user2" == "user1"
```

Result:

```
False
```

Python will not execute the `if` block.

If you have an `else`, Python executes that instead.

---

# 7. What is `else`?

`else` means:

> If the `if` condition is not true, execute this block.

Structure:

```
if condition:
    statement
else:
    statement
```

Example:

```
cpu = 90

if cpu > 80:
    print("High CPU")
else:
    print("CPU is normal")
```

Because:

```
90 > 80
```

is `True`, output is:

```
High CPU
```

---

# 8. Your Complete Example

```
details = {
    "hostname": "dbserver",
    "server_ip": "192.168.1.3",
    "port": "7878",
    "user_name": "user1",
    "domain": "LOCAL"
}

if details["user_name"] == "user1":
    print("Server running using admin credentials")
else:
    print("Server running, not an admin user")
```

### Execution flow

```
Start
  ↓
Read details["user_name"]
  ↓
Value = "user1"
  ↓
Compare with "user1"
  ↓
True
  ↓
Execute IF
  ↓
Print admin credentials message
  ↓
End
```

If the value were `"user2"`:

```
Start
  ↓
Read details["user_name"]
  ↓
Value = "user2"
  ↓
Compare with "user1"
  ↓
False
  ↓
Skip IF
  ↓
Execute ELSE
  ↓
Print non-admin message
  ↓
End
```

---

# 9. Indentation — Very Important in Python

This is one of the things you were asking about earlier.

Correct:

```
if condition:
    print("A")
else:
    print("B")
```

Notice:

```
if      → Level 0
print   → Level 1

else    → Level 0
print   → Level 1
```

The `if` and `else` belong to the **same level**.

The statements inside them are indented.

Think about the structure:

```
if condition:
│
└── print()
    
else:
│
└── print()
```

In normal Python style, one indentation level is **4 spaces**.

---

# 10. Why Do We Need Indentation?

Python uses indentation to know which statements belong to a block.

For example:

```
if cpu > 80:
    print("High CPU")
    print("Send alert")
```

Both `print()` statements belong to the `if`.

But:

```
if cpu > 80:
    print("High CPU")

print("Monitoring completed")
```

The second `print()` is outside the `if`.

The indentation tells Python where the block ends.

---

# 11. Colon `:`

Notice:

```
if details["user_name"] == "user1":
```

There is a:

```
:
```

at the end.

The colon tells Python:

> A block of code is starting here.

Then the next line must be indented:

```
if condition:
    print("something")
```

The same applies to:

```
else:
    print("something")
```

---

# 12. Real Platform Engineering Example

This is where the concept becomes useful.

Imagine your automation script receives server information:

```
server = {
    "hostname": "dbserver",
    "environment": "production",
    "status": "running"
}
```

You want to check whether the server is running.

```
if server["status"] == "running":
    print("Server is running")
else:
    print("Server is not running")
```

The decision is:

```
status
  ↓
"running"
  ↓
compare
  ↓
True / False
  ↓
action
```

---

# 13. Another Real Example — Production Server

```
server = {
    "hostname": "dbserver",
    "environment": "production",
    "status": "running"
}

if server["environment"] == "production":
    print("Production server detected")
else:
    print("Non-production server")
```

Here we are checking:

```
server["environment"]
```

against:

```
"production"
```

---

# 14. Combining Dictionary + Boolean Conditions

You can combine conditions.

```
server = {
    "hostname": "dbserver",
    "environment": "production",
    "status": "running"
}

if server["environment"] == "production" and server["status"] == "running":
    print("Production server is running")
else:
    print("Server does not meet the condition")
```

Python checks:

```
Is environment production?
        AND
Is status running?
```

Both must be true because we used:

```
and
```

---

# 15. Using `elif`

You already learned `elif`.

It is useful when you have more than two possibilities.

Example:

```
status = "warning"

if status == "running":
    print("Server is running")
elif status == "warning":
    print("Server requires attention")
else:
    print("Server is down")
```

Flow:

```
running?
   ↓ No

warning?
   ↓ Yes

Print warning
```

---

# 16. Real-Time Example — Server Status

```
server = {
    "hostname": "web01",
    "status": "warning"
}

if server["status"] == "running":
    print("Server is healthy")

elif server["status"] == "warning":
    print("Server needs attention")

else:
    print("Server is down")
```

This pattern is much closer to what you will eventually use in automation scripts.

---

# 17. Important Dictionary + Condition Pattern

You should become comfortable reading this:

```
if details["user_name"] == "user1":
```

Break it into pieces:

```
details
   ↓
dictionary

["user_name"]
   ↓
get this key

==
   ↓
compare

"user1"
   ↓
expected value
```

So the whole thing means:

> **Check whether the `user_name` stored inside `details` is equal to `"user1"`.**

---

# 18. One Important Improvement to Your Example

You called the user `"user1"` an **admin credential**.

But your dictionary doesn't actually tell Python that `"user1"` is an administrator.

You are only saying:

```
if details["user_name"] == "user1":
```

That means:

> If username is `user1`.

It does **not logically mean**:

> If user is an administrator.

A better structure would eventually be:

```
details = {
    "hostname": "dbserver",
    "server_ip": "192.168.1.3",
    "port": "7878",
    "user_name": "user1",
    "role": "admin",
    "domain": "LOCAL"
}
```

Then:

```
if details["role"] == "admin":
    print("Server accessed using admin credentials")
else:
    print("Server accessed using non-admin credentials")
```

This is better automation design because you're checking the **actual property you care about**, rather than assuming a particular username represents an admin.

---

# 19. Production Mental Model

For Platform Engineering, think of this pattern:

```
Get information
      ↓
Store information
      ↓
Dictionary
      ↓
Check value
      ↓
if / elif / else
      ↓
Take action
```

Example:

```
server = {
    "hostname": "web01",
    "cpu": 85,
    "memory": 70,
    "status": "running"
}

if server["cpu"] > 80:
    print("High CPU alert")

elif server["memory"] > 80:
    print("High memory alert")

else:
    print("Server utilisation normal")
```

This is the basic foundation for building monitoring and automation logic.

---

# 20. Notes to Remember

### `if`

Used to make a decision:

```
if condition:
```

### `elif`

Used to check another condition:

```
elif condition:
```

### `else`

Used when previous conditions are false:

```
else:
```

### `==`

Used for comparison:

```
a == b
```

### `=`

Used for assignment:

```
a = b
```

### Dictionary access

```
details["user_name"]
```

means:

> Get the value associated with `user_name`.

### Indentation

```
if condition:
    print("inside if")
```

The indented line belongs to the `if`.

---

## The most important pattern for you now

```
data = {
    "key": "value"
}

if data["key"] == "expected_value":
    print("Condition is true")
else:
    print("Condition is false")
```

You should be able to read that structure without thinking too much before we move further into **dictionary + loops + real infrastructure data**.