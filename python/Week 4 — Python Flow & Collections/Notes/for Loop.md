# Python Week 4 — `for` Loop

## 1. What is a Loop?

A loop is used to **repeat the same block of code multiple times**.

For example, if you have multiple servers:

```
servers = ["web01", "web02", "web03"]
```

Instead of writing:

```
print("Checking:", servers[0])
print("Checking:", servers[1])
print("Checking:", servers[2])
```

you can use a `for` loop:

```
for server in servers:
    print("Checking:", server)
```

Output:

```
Checking: web01
Checking: web02
Checking: web03
```

---

# 2. Basic Syntax

The basic syntax is:

```
for variable in collection:
    statement
```

Example:

```
servers = ["web01", "web02", "web03"]

for server in servers:
    print(server)
```

Understand each part:

```
for      → Python loop keyword

server   → variable that receives the current item

in       → tells Python to take items from

servers  → collection/list

:        → starts the loop block
```

---

# 3. What Does `for server in servers:` Mean?

This is the most important part.

```
for server in servers:
```

Suppose:

```
servers = ["web01", "web02", "web03"]
```

Python takes one item at a time.

### First iteration

```
server = "web01"
```

Then:

```
print(server)
```

Output:

```
web01
```

### Second iteration

```
server = "web02"
```

Output:

```
web02
```

### Third iteration

```
server = "web03"
```

Output:

```
web03
```

So:

```
servers
   ↓
web01 → execute code
   ↓
web02 → execute code
   ↓
web03 → execute code
```

---

# 4. `server` Is Just a Variable

`server` is **not a special Python keyword**.

You could write:

```
for x in servers:
    print(x)
```

This works.

But:

```
for server in servers:
    print(server)
```

is better because the variable name describes the data.

Other examples:

```
for service in services:
    print(service)
```

```
for file in files:
    print(file)
```

```
for user in users:
    print(user)
```

The general pattern is:

```
for item in collection:
    # use item
```

---

# 5. Indentation in a `for` Loop

Remember the indentation rule:

```
for server in servers:
    print(server)
```

Visually:

```
for server in servers:    ← Level 0
    print(server)         ← Level 1
```

The indented code belongs to the loop.

You can have multiple statements:

```
for server in servers:
    print("Server:", server)
    print("Checking server")
```

Both lines execute for every server.

---

# 6. Real Platform Engineering Example — Disk Check

You already practiced this on your Linux server.

```
import psutil

mounts = ["/", "/home", "/var", "/opt"]

for mount in mounts:
    disk = psutil.disk_usage(mount)
    print(mount, disk.percent)
```

Your output was:

```
/ 56.0
/home 56.0
/var 56.0
/opt 56.0
```

Here:

```
mounts = ["/", "/home", "/var", "/opt"]
```

is the collection.

And:

```
for mount in mounts:
```

means:

```
mount = "/"
mount = "/home"
mount = "/var"
mount = "/opt"
```

Python handles those iterations automatically.

---

# 7. Why Loops Are Important for Platform Engineers

In real Platform Engineering, you may need to perform the **same operation against many objects**.

For example:

```
Multiple servers
Multiple services
Multiple disks
Multiple files
Multiple containers
Multiple applications
Multiple users
Multiple configuration files
```

Instead of writing the same code repeatedly, use a loop.

Example:

```
servers = ["web01", "web02", "db01", "redis01"]

for server in servers:
    print("Checking:", server)
```

Output:

```
Checking: web01
Checking: web02
Checking: db01
Checking: redis01
```

---

# 8. Loop With a Condition

You can combine a loop with `if`.

Example:

```
servers = ["web01", "web02", "db01"]

for server in servers:
    if server == "db01":
        print(server, "is a database server")
```

Output:

```
db01 is a database server
```

This is where your previous topics start connecting:

```
for
 ↓
iterate through items

if
 ↓
make a decision for each item
```

---

# 9. Loop Through Services

```
services = ["nginx", "redis", "postgresql"]

for service in services:
    print("Checking service:", service)
```

Output:

```
Checking service: nginx
Checking service: redis
Checking service: postgresql
```

Later, instead of `print()`, you can perform an actual service check.

Conceptually:

```
service
   ↓
check service
   ↓
running?
   ↓
yes / no
```

---

# 10. Loop Through Files

A Platform Engineer may need to process multiple configuration or log files.

```
files = [
    "app.log",
    "nginx.log",
    "error.log"
]

for file in files:
    print("Processing:", file)
```

Output:

```
Processing: app.log
Processing: nginx.log
Processing: error.log
```

---

# 11. Loop Through Numbers

You can also loop through a sequence of numbers.

For example:

```
numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)
```

Output:

```
1
2
3
4
5
```

This introduces the next related concept, `range()`, which lets you generate numbers without manually creating the list.

---

# 12. Loop Execution Model

Suppose:

```
servers = ["web01", "web02", "web03"]
```

and:

```
for server in servers:
    print("Checking:", server)
```

Execution is:

```
Iteration 1
server = web01
        ↓
print()

Iteration 2
server = web02
        ↓
print()

Iteration 3
server = web03
        ↓
print()

No more items
        ↓
Loop ends
```

---

# 13. Important Terms

### Collection

The group of items:

```
servers = ["web01", "web02", "web03"]
```

### Iteration

One execution of the loop.

For three servers, there are three iterations.

### Loop variable

The variable receiving the current item:

```
for server in servers:
```

Here:

```
server → loop variable
```

### Loop body

The indented code:

```
for server in servers:
    print(server)
```

This is the **loop body**:

```
print(server)
```

---

# 14. One More Real-Time Example

Suppose you want to check several application ports later.

For now, just understand the loop:

```
ports = [80, 443, 3000, 5432]

for port in ports:
    print("Checking port:", port)
```

Output:

```
Checking port: 80
Checking port: 443
Checking port: 3000
Checking port: 5432
```

The loop saves you from writing four separate `print()` statements.

---

# 15. What We Have Learned

Your current Week 4 progress is:

```
Week 4 — Python Flow & Collections

✓ if
✓ elif
✓ else
✓ match
✓ Boolean logic
✓ Loops — basic for loop

Next:
→ break
→ continue
→ range
→ enumerate
→ zip
→ Lists
→ Tuples
→ Dictionaries
→ Sets
→ Nested structures
→ Comprehensions
```

For the **basic `for` loop**, remember this one pattern:

```
for item in collection:
    # operation on item
```

And the meaning is:

> **Take each item from the collection, one at a time, and execute the indented code for each item.**