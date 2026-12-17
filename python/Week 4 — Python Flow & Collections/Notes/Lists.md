# Python Week 4 — Lists: Detailed Notes

## 1. What is a List?

A **list** is a Python collection used to store multiple values in one variable.

```
servers = ["web01", "web02", "db01", "app01"]
```

Instead of:

```
server1 = "web01"
server2 = "web02"
server3 = "db01"
server4 = "app01"
```

we can keep them together:

```
servers = ["web01", "web02", "db01", "app01"]
```

### Basic syntax

```
list_name = [value1, value2, value3]
```

The `[` and `]` define the list.

---

# 2. Why Lists are important for Platform Engineering

Platform Engineering involves working with groups of resources.

For example:

```
servers = ["web01", "web02", "db01"]
```

```
services = ["nginx", "docker", "redis", "postgresql"]
```

```
ports = [80, 443, 8080, 5432]
```

```
environments = ["dev", "test", "prod"]
```

A script can then loop through these values and perform an operation on each one.

Example:

```
servers = ["web01", "web02", "db01"]

for server in servers:
    print("Checking:", server)
```

Output:

```
Checking: web01
Checking: web02
Checking: db01
```

---

# 3. Lists are Ordered

A list maintains the order in which you put the items.

```
servers = ["web01", "web02", "db01"]
```

The order is:

```
web01
web02
db01
```

If you change the order:

```
servers = ["db01", "web01", "web02"]
```

the list now has a different order.

This matters when your automation depends on a particular sequence.

---

# 4. List Index

Python uses an **index** to identify the position of an item.

Important:

> Python starts indexing from `0`.

Example:

```
servers = ["web01", "web02", "db01"]
```

The indexes are:

```
Index       Value

  0         web01
  1         web02
  2         db01
```

So:

```
print(servers[0])
```

Output:

```
web01
```

And:

```
print(servers[2])
```

Output:

```
db01
```

---

# 5. Why does Python start from 0?

This is simply how Python's indexing works.

For a list containing three items:

```
servers = ["web01", "web02", "db01"]
```

there are three positions:

```
0
1
2
```

Not:

```
1
2
3
```

You must remember this when accessing list elements.

---

# 6. Accessing List Items

```
servers = ["web01", "web02", "db01", "redis01"]

print(servers[0])
print(servers[1])
print(servers[2])
print(servers[3])
```

Output:

```
web01
web02
db01
redis01
```

The general pattern is:

```
list_name[index]
```

---

# 7. Negative Indexing

Python also supports negative indexes.

```
servers = ["web01", "web02", "db01", "redis01"]
```

Negative indexes work from the end:

```
-4        -3        -2        -1
 ↓         ↓         ↓         ↓
web01    web02     db01     redis01
```

So:

```
print(servers[-1])
```

gives:

```
redis01
```

And:

```
print(servers[-2])
```

gives:

```
db01
```

This is useful when you need the last item.

---

# 8. Changing a List Item

Lists are **mutable**.

Mutable means:

> You can change the contents of an existing list.

Example:

```
servers = ["web01", "web02", "db01"]

servers[1] = "web03"

print(servers)
```

Output:

```
["web01", "web03", "db01"]
```

We changed:

```
web02
```

to:

```
web03
```

using:

```
servers[1] = "web03"
```

---

# 9. Adding an Item — `append()`

`append()` adds an item to the **end** of a list.

```
servers = ["web01", "web02"]

servers.append("db01")

print(servers)
```

Output:

```
["web01", "web02", "db01"]
```

### Real use

Suppose your script discovers another server:

```
servers.append("redis01")
```

Now the list contains:

```
web01
web02
db01
redis01
```

---

# 10. Adding Multiple Items — `extend()`

`extend()` adds multiple items from another iterable.

```
servers = ["web01", "web02"]

new_servers = ["db01", "redis01"]

servers.extend(new_servers)

print(servers)
```

Output:

```
["web01", "web02", "db01", "redis01"]
```

Difference:

```
append() → adds one item
extend() → adds multiple items
```

---

# 11. Inserting an Item — `insert()`

`insert()` allows you to add an item at a particular index.

```
servers = ["web01", "web03"]

servers.insert(1, "web02")

print(servers)
```

Output:

```
["web01", "web02", "web03"]
```

Syntax:

```
list.insert(index, value)
```

---

# 12. Removing an Item — `remove()`

`remove()` removes a specific value.

```
servers = ["web01", "web02", "db01"]

servers.remove("web02")

print(servers)
```

Output:

```
["web01", "db01"]
```

Important:

`remove()` looks for the **value**, not the index.

---

# 13. Removing Using `pop()`

`pop()` removes an item using its index and returns that item.

```
servers = ["web01", "web02", "db01"]

removed_server = servers.pop(1)

print("Removed:", removed_server)
print("Remaining:", servers)
```

Output:

```
Removed: web02
Remaining: ["web01", "db01"]
```

Difference:

```
remove("web02")
       ↓
remove by value

pop(1)
       ↓
remove by index
```

---

# 14. Checking Whether an Item Exists

Use `in`.

```
servers = ["web01", "web02", "db01"]

if "db01" in servers:
    print("Database server exists")
```

Output:

```
Database server exists
```

You can also use `not in`:

```
if "redis01" not in servers:
    print("Redis server is not configured")
```

---

# 15. Finding the Number of Items — `len()`

`len()` returns the number of items.

```
servers = ["web01", "web02", "db01"]

print(len(servers))
```

Output:

```
3
```

Example:

```
if len(servers) > 10:
    print("Large server inventory")
```

---

# 16. Looping Through a List

This is one of the most important patterns.

```
services = ["nginx", "docker", "redis"]

for service in services:
    print("Checking:", service)
```

Output:

```
Checking: nginx
Checking: docker
Checking: redis
```

The loop automatically takes one item at a time.

```
services
   ↓
nginx
   ↓
docker
   ↓
redis
```

---

# 17. List + `if`

You can combine lists with conditions.

```
services = ["nginx", "docker", "redis"]

for service in services:

    if service == "nginx":
        print("Web service:", service)
    else:
        print("Other service:", service)
```

This is where your previous concepts start working together.

You now have:

```
List
 ↓
Loop
 ↓
if condition
 ↓
Action
```

---

# 18. List Slicing

You can get a portion of a list using slicing.

```
servers = ["web01", "web02", "web03", "db01", "redis01"]
```

```
print(servers[0:3])
```

Output:

```
["web01", "web02", "web03"]
```

The general syntax is:

```
list[start:stop]
```

Important:

> The `stop` index is not included.

So:

```
servers[0:3]
```

means:

```
index 0 → web01
index 1 → web02
index 2 → web03
index 3 → STOP
```

---

# 19. Getting Everything From a Position

```
print(servers[2:])
```

Output:

```
["web03", "db01", "redis01"]
```

Meaning:

> Start at index `2` and continue to the end.

---

# 20. Getting Everything Before a Position

```
print(servers[:3])
```

Output:

```
["web01", "web02", "web03"]
```

Meaning:

> Start from the beginning and stop before index `3`.

---

# 21. Sorting a List

You can sort a list using `sort()`.

```
servers = ["web03", "web01", "web02"]

servers.sort()

print(servers)
```

Output:

```
["web01", "web02", "web03"]
```

This can be useful when you want predictable ordering in automation output.

---

# 22. Reversing a List

```
servers = ["web01", "web02", "web03"]

servers.reverse()

print(servers)
```

Output:

```
["web03", "web02", "web01"]
```

---

# 23. Important List Methods

For your current Python level, know these:

|Method|Purpose|
|---|---|
|`append()`|Add one item to the end|
|`extend()`|Add multiple items|
|`insert()`|Add an item at a specific position|
|`remove()`|Remove an item by value|
|`pop()`|Remove an item by index|
|`sort()`|Sort the list|
|`reverse()`|Reverse the list|
|`clear()`|Remove all items|

Example:

```
servers = ["web01", "web02"]
```

---

# 24. `clear()`

Removes all items:

```
servers = ["web01", "web02", "db01"]

servers.clear()

print(servers)
```

Output:

```
[]
```

The list still exists, but it is empty.

---

# 25. Useful Built-in Functions With Lists

You should also know:

```
len()
```

Number of items.

```
min()
```

Smallest value.

```
max()
```

Largest value.

```
sum()
```

Total of numeric values.

For example:

```
ports = [80, 443, 8080]

print(len(ports))
print(min(ports))
print(max(ports))
```

---

# 26. List of CPU Measurements

This connects directly with the `psutil` practice you were doing.

```
import psutil

cpu_values = []

for i in range(5):
    cpu = psutil.cpu_percent(interval=1)
    cpu_values.append(cpu)

print(cpu_values)
```

You might get:

```
[0.7, 1.2, 0.9, 3.4, 2.1]
```

Now you have collected multiple CPU measurements into one list.

You could then calculate:

```
print("Highest CPU:", max(cpu_values))
```

This is a much more realistic use of a list than simply creating a list and printing it.

---

# 27. List of Disk Paths

You can also use a list for the disk paths you practiced earlier:

```
paths = ["/", "/home", "/var", "/opt"]

for path in paths:
    print("Checking:", path)
```

Output:

```
Checking: /
Checking: /home
Checking: /var
Checking: /opt
```

Later, you can combine this with `psutil`:

```
import psutil

paths = ["/", "/home", "/var", "/opt"]

for path in paths:
    disk = psutil.disk_usage(path)
    print(path, disk.percent)
```

That is the direction we want to take your Python practice: **collection + loop + system information + decision-making**.

---

# 28. List + `enumerate()`

You just learned `enumerate()`.

It works naturally with lists:

```
servers = ["web01", "web02", "db01"]

for number, server in enumerate(servers, start=1):
    print("Server", number, ":", server)
```

Output:

```
Server 1 : web01
Server 2 : web02
Server 3 : db01
```

So now you should understand the relationship:

```
List
 ↓
enumerate()
 ↓
index + value
```

---

# 29. List + `zip()`

You also just learned `zip()`.

It works with lists:

```
servers = ["web01", "web02", "db01"]
ips = ["192.168.2.10", "192.168.2.11", "192.168.2.20"]

for server, ip in zip(servers, ips):
    print(server, ip)
```

So:

```
List 1 + List 2
       ↓
      zip()
       ↓
corresponding values
```

---

# 30. Production-Oriented Example

Let's put several things you've learned together.

```
import psutil

servers = ["web01", "web02", "db01"]

for number, server in enumerate(servers, start=1):

    print("Checking server", number, ":", server)

    cpu = psutil.cpu_percent(interval=1)

    if cpu > 80:
        print("Status: HIGH CPU")

    elif cpu > 50:
        print("Status: MEDIUM CPU")

    else:
        print("Status: NORMAL CPU")

    print("----------------")
```

This combines:

```
List
 ↓
enumerate()
 ↓
for loop
 ↓
psutil
 ↓
if / elif / else
 ↓
output
```

This is much closer to how you should eventually think about Python as a Platform Engineer.

---

# 31. Important Characteristics of Lists

Remember these four properties:

### Ordered

Items maintain their order.

### Mutable

You can modify the list.

### Indexed

You can access items using indexes.

### Duplicates allowed

```
servers = ["web01", "web01", "web02"]
```

This is valid.

Unlike a `set`, a list allows duplicate values.

---

# 32. List vs Tuple vs Set vs Dictionary

You don't need to master the other collections yet, but understand the basic difference:

```
List
 ↓
["web01", "web02", "db01"]
 ↓
ordered, mutable, duplicates allowed
```

```
Tuple
 ↓
("web01", "web02", "db01")
 ↓
ordered, generally used for fixed data
```

```
Set
 ↓
{"web01", "web02", "db01"}
 ↓
unique values
```

```
Dictionary
 ↓
{"web01": "192.168.2.10"}
 ↓
key → value
```

We'll study those separately.

---

# 33. What You Should Remember From Lists

Don't try to memorize every method today.

For your Platform Engineering Python foundation, make sure these are clear:

```
1. Create a list
2. Index
3. Negative index
4. Modify an item
5. append()
6. extend()
7. insert()
8. remove()
9. pop()
10. in / not in
11. len()
12. Loop through a list
13. Slicing
14. sort()
15. reverse()
```

And especially understand these patterns:

```
servers = ["web01", "web02", "db01"]
```

```
servers[0]
```

```
servers.append("redis01")
```

```
servers.remove("web02")
```

```
len(servers)
```

```
for server in servers:
    print(server)
```