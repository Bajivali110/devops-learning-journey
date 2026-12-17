# Python Week 4 — `enumerate()` Detailed Notes

## 1. What is `enumerate()`?

`enumerate()` is a **built-in Python function** used with loops when you need:

- the **position/count** of an item
- and the **actual item**

at the same time.

Simple meaning:

> **`enumerate()` gives you the item and its index while looping.**

---

# 2. Why do we need `enumerate()`?

Consider this list:

```
servers = ["web01", "web02", "web03", "web04"]
```

A normal loop gives you only the server:

```
for server in servers:
    print(server)
```

Output:

```
web01
web02
web03
web04
```

But suppose you want:

```
Server 1 → web01
Server 2 → web02
Server 3 → web03
Server 4 → web04
```

You need both:

```
position + value
```

`enumerate()` provides both.

---

# 3. Basic Syntax

```
for index, item in enumerate(collection):
    # code
```

For example:

```
servers = ["web01", "web02", "web03", "web04"]

for index, server in enumerate(servers):
    print(index, server)
```

Output:

```
0 web01
1 web02
2 web03
3 web04
```

---

# 4. What are `index` and `item`?

This is an important point.

In:

```
for index, server in enumerate(servers):
```

there are two variables:

```
index  → position
server → actual value
```

Python gives them values on every iteration.

```
index = 0     server = web01
index = 1     server = web02
index = 2     server = web03
index = 3     server = web04
```

You can name these variables anything.

This is valid:

```
for number, server in enumerate(servers):
    print(number, server)
```

This is also valid:

```
for position, server_name in enumerate(servers):
    print(position, server_name)
```

The names are your choice.

---

# 5. Why does `enumerate()` start from 0?

By default:

```
enumerate(servers)
```

starts counting from `0`.

So:

```
0 → web01
1 → web02
2 → web03
3 → web04
```

This is because Python commonly uses **zero-based indexing**.

If you want the displayed number to start from `1`, you can use:

```
for number, server in enumerate(servers, start=1):
    print(number, server)
```

Output:

```
1 web01
2 web02
3 web03
4 web04
```

This is usually more readable for humans.

---

# 6. `start=1`

The second argument lets you choose the starting number.

```
enumerate(servers, start=1)
```

means:

> Start counting from 1 instead of 0.

Example:

```
servers = ["web01", "web02", "web03"]

for number, server in enumerate(servers, start=1):
    print("Server", number, ":", server)
```

Output:

```
Server 1 : web01
Server 2 : web02
Server 3 : web03
```

---

# 7. Difference Between `range()` and `enumerate()`

You already learned `range()`.

### `range()`

Used when you mainly need a sequence of numbers.

```
for i in range(5):
    print(i)
```

Output:

```
0
1
2
3
4
```

### `enumerate()`

Used when you need the **position and the actual item**.

```
servers = ["web01", "web02", "web03"]

for i, server in enumerate(servers):
    print(i, server)
```

Output:

```
0 web01
1 web02
2 web03
```

Remember:

```
range()     → numbers
enumerate() → index + item
```

---

# 8. Without `enumerate()`

You can technically achieve the same thing using `range()`:

```
servers = ["web01", "web02", "web03"]

for i in range(len(servers)):
    print(i, servers[i])
```

Output:

```
0 web01
1 web02
2 web03
```

But this is more complicated.

Instead:

```
for i, server in enumerate(servers):
    print(i, server)
```

is cleaner.

So in Python, when you need **index + value**, `enumerate()` is generally the better approach.

---

# 9. Real Platform Engineering Example — Server Checks

Suppose an automation script checks several servers.

```
servers = ["web01", "web02", "web03", "db01"]

for number, server in enumerate(servers, start=1):
    print("Checking server", number, ":", server)
```

Output:

```
Checking server 1 : web01
Checking server 2 : web02
Checking server 3 : web03
Checking server 4 : db01
```

This is useful when your automation produces logs.

Instead of:

```
Checking web01
Checking web02
Checking web03
Checking db01
```

you can clearly see:

```
Checking server 1 : web01
Checking server 2 : web02
Checking server 3 : web03
Checking server 4 : db01
```

---

# 10. Real Example — Processing Configuration Files

Suppose you have:

```
files = [
    "app.conf",
    "nginx.conf",
    "database.conf",
    "redis.conf"
]
```

You can process them like this:

```
for number, file in enumerate(files, start=1):
    print("Processing file", number, ":", file)
```

Output:

```
Processing file 1 : app.conf
Processing file 2 : nginx.conf
Processing file 3 : database.conf
Processing file 4 : redis.conf
```

This kind of numbering is useful in automation output and troubleshooting.

---

# 11. `enumerate()` With `if`

You can combine it with the `if` statement you already learned.

```
servers = ["web01", "web02", "db01", "web03"]

for number, server in enumerate(servers, start=1):

    if server == "db01":
        print("Database server found at position:", number)

    print("Checking:", server)
```

Output:

```
Checking: web01
Checking: web02
Database server found at position: 3
Checking: db01
Checking: web03
```

Here:

```
enumerate() → gives position
if          → checks the server
print()     → displays the result
```

You are now combining concepts instead of learning each Python feature in isolation.

---

# 12. `enumerate()` With `continue`

You can also combine it with the previous point.

```
servers = ["web01", "maintenance01", "web02", "web03"]

for number, server in enumerate(servers, start=1):

    if server == "maintenance01":
        continue

    print(number, server)
```

Output:

```
1 web01
3 web02
4 web03
```

Notice something important:

`continue` skips the item, but the enumeration still counts it.

So `maintenance01` was position `2`, even though we didn't print it.

---

# 13. `enumerate()` With `break`

You can also combine it with `break`.

```
servers = ["web01", "web02", "web03", "web04"]

for number, server in enumerate(servers, start=1):

    print("Checking:", number, server)

    if server == "web03":
        print("Required server found")
        break
```

Output:

```
Checking: 1 web01
Checking: 2 web02
Checking: 3 web03
Required server found
```

The loop stops at `web03`.

---

# 14. `enumerate()` With Your `psutil` Practice

You can combine `enumerate()` with your CPU monitoring practice:

```
import psutil
import time

for check_number, _ in enumerate(range(5), start=1):

    cpu = psutil.cpu_percent(interval=1)

    print("CPU Check:", check_number)
    print("CPU Usage:", cpu, "%")
    print("----------------")

    time.sleep(1)
```

Here the purpose of `enumerate()` is to give a readable check number:

```
CPU Check: 1
CPU Usage: 0.7 %
----------------
CPU Check: 2
CPU Usage: 1.2 %
----------------
CPU Check: 3
CPU Usage: 2.0 %
----------------
```

You don't necessarily need `enumerate()` for this particular case; `range()` alone is sufficient. This is an example to understand how the concepts can be combined.

---

# 15. Important: `enumerate()` Does Not Change the List

This:

```
servers = ["web01", "web02", "web03"]

for number, server in enumerate(servers):
    print(number, server)
```

does **not** modify the original list.

The list remains:

```
web01
web02
web03
```

`enumerate()` simply provides additional information while the loop is running.

---

# 16. Common Mistake

Don't confuse:

```
for server in servers:
```

with:

```
for number, server in enumerate(servers):
```

The first gives:

```
server
```

The second gives:

```
number + server
```

That's the whole purpose.

---

# 17. Another Common Mistake

This:

```
for number, server in servers:
```

is **not** the correct way to enumerate a normal list of strings.

Use:

```
for number, server in enumerate(servers):
```

`enumerate()` creates the pairs needed for the two variables.

Conceptually:

```
enumerate(servers)

↓

(0, "web01")
(1, "web02")
(2, "web03")
(3, "web04")
```

Then Python assigns:

```
number ← 0
server ← web01
```

then:

```
number ← 1
server ← web02
```

and so on.

---

# 18. General Syntax to Remember

```
for index, value in enumerate(list):
    print(index, value)
```

Or, for human-friendly numbering:

```
for number, value in enumerate(list, start=1):
    print(number, value)
```

---

# 19. Platform Engineer Mental Model

Think about an automation script processing resources:

```
Resources
    ↓
enumerate()
    ↓
position + resource
    ↓
process/check resource
    ↓
logging/reporting
```

For example:

```
1 → web01
2 → web02
3 → web03
4 → db01
5 → redis01
```

This becomes useful when you have many items and your script needs to report **which item it is currently processing**.

---

## 20. One-Line Definition

> **`enumerate()` allows you to loop through a collection while getting both the item's index and its value.**

### Remember this

```
for item in items:
    → value only

for index, item in enumerate(items):
    → index + value
```

And:

```
enumerate(items)
→ starts at 0 by default

enumerate(items, start=1)
→ starts at 1
```

**Next point in your roadmap: `zip()`**.