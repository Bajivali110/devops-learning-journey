# Python Week 4 — Tuple

A **tuple** is a collection in Python that stores multiple values together.

The most important characteristic is:

> **A tuple is ordered and immutable.**

"Immutable" means **after creating the tuple, you cannot directly change, add, or remove its elements.**

---

## 1. Basic Tuple

```
server = ("web01", "192.168.2.10", 443)
```

This contains three pieces of information:

```
web01
192.168.2.10
443
```

The parentheses `()` are commonly used to create a tuple.

You can check it:

```
print(server)
```

Output:

```
('web01', '192.168.2.10', 443)
```

---

# 2. Why do we need Tuple?

Think about a server record.

A server may have:

```
Server Name
IP Address
Port
```

You can represent one server as:

```
server = ("web01", "192.168.2.10", 443)
```

These three values belong together.

If that record should be treated as a fixed group while your program is processing it, a tuple is useful.

---

# 3. Tuple vs List

You already learned lists.

### List

```
server = ["web01", "192.168.2.10", 443]
```

You can change it:

```
server[0] = "web02"
```

### Tuple

```
server = ("web01", "192.168.2.10", 443)
```

You cannot do:

```
server[0] = "web02"
```

That will raise an error.

So remember:

```
List
→ collection can be modified

Tuple
→ collection should remain fixed
```

---

# 4. What does "Immutable" Actually Mean?

This is the most important concept.

Suppose:

```
server = ("web01", "192.168.2.10", 443)
```

You cannot change: 

```
server[0]
server[1]
server[2]
```

For example:

```
server[1] = "192.168.2.20"
```

Python will reject this.

The tuple itself cannot be modified.

---

# 5. Tuple Indexing

Tuples use indexes exactly like lists.

```
server = ("web01", "192.168.2.10", 443)
```

Indexes:

```
Index       Value
----------------------
  0         web01
  1         192.168.2.10
  2         443
```

Therefore:

```
print(server[0])
```

Output:

```
web01
```

```
print(server[1])
```

Output:

```
192.168.2.10
```

```
print(server[2])
```

Output:

```
443
```

---

# 6. Negative Indexing

Just like lists, tuples support negative indexes.

```
server = ("web01", "192.168.2.10", 443)
```

Think:

```
 -3          -2          -1
  ↓           ↓           ↓
web01     192.168.2.10   443
```

So:

```
print(server[-1])
```

Output:

```
443
```

---

# 7. Tuple With a Loop

You can loop through a tuple.

```
server = ("web01", "192.168.2.10", 443)

for value in server:
    print(value)
```

Output:

```
web01
192.168.2.10
443
```

The same `for` loop concept you already learned with lists works here.

---

# 8. Real-Time Example — Server Details

Let's say you have information for several servers.

```
servers = (
    ("web01", "192.168.2.10", 443),
    ("web02", "192.168.2.11", 443),
    ("db01", "192.168.2.20", 5432)
)
```

Here we have:

```
Tuple
  ↓
contains multiple server records
  ↓
each server record is also a tuple
```

Visually:

```
servers
│
├── ("web01", "192.168.2.10", 443)
│
├── ("web02", "192.168.2.11", 443)
│
└── ("db01", "192.168.2.20", 5432)
```

This is called a **nested structure**, which we'll study later in your roadmap.

---

# 9. Processing the Server Records

You can do:

```
servers = (
    ("web01", "192.168.2.10", 443),
    ("web02", "192.168.2.11", 443),
    ("db01", "192.168.2.20", 5432)
)

for server, ip, port in servers:
    print("Server:", server)
    print("IP:", ip)
    print("Port:", port)
    print("----------------")
```

Output:

```
Server: web01
IP: 192.168.2.10
Port: 443
----------------
Server: web02
IP: 192.168.2.11
Port: 443
----------------
Server: db01
IP: 192.168.2.20
Port: 5432
----------------
```

This is an important pattern.

The tuple:

```
("web01", "192.168.2.10", 443)
```

is automatically unpacked into:

```
server
ip
port
```

---

# 10. Tuple Unpacking

This deserves special attention.

Suppose:

```
server = ("web01", "192.168.2.10", 443)
```

You can write:

```
name, ip, port = server
```

Now Python assigns:

```
name → web01
ip   → 192.168.2.10
port → 443
```

Then:

```
print(name)
print(ip)
print(port)
```

Output:

```
web01
192.168.2.10
443
```

This is called **tuple unpacking**.

---

# 11. Why is Tuple Unpacking Useful?

Suppose your automation receives server information.

Instead of:

```
server[0]
server[1]
server[2]
```

you can write:

```
name, ip, port = server
```

Then your code becomes easier to understand:

```
print("Server:", name)
print("IP:", ip)
print("Port:", port)
```

This becomes especially useful when processing structured data.

---

# 12. Real-Time Platform Engineering Example — Monitoring

Suppose you want to monitor specific services.

```
services = (
    ("nginx", 80),
    ("node", 3000),
    ("postgresql", 5432)
)

for service, port in services:
    print("Checking:", service)
    print("Port:", port)
```

Output:

```
Checking: nginx
Port: 80
Checking: node
Port: 3000
Checking: postgresql
Port: 5432
```

The tuple keeps the related information together:

```
service + port
```

---

# 13. Real-Time Platform Engineering Example — Fixed Configuration

Suppose your script needs a fixed monitoring target:

```
monitor_target = ("api-server", "192.168.2.50", 3000)
```

You can unpack it:

```
server, ip, port = monitor_target

print("Monitoring:", server)
print("Address:", ip)
print("Port:", port)
```

Output:

```
Monitoring: api-server
Address: 192.168.2.50
Port: 3000
```

The tuple is useful here because the three values form one fixed record.

---

# 14. Tuple + `if`

You can combine tuples with the `if` conditions you've already learned.

```
servers = (
    ("web01", "production"),
    ("web02", "testing"),
    ("db01", "production")
)

for server, environment in servers:

    if environment == "production":
        print(server, "is a production server")
```

Output:

```
web01 is a production server
db01 is a production server
```

Here you are combining:

```
Tuple
   ↓
for loop
   ↓
tuple unpacking
   ↓
if condition
```

---

# 15. Tuple + `zip()`

This connects directly to the previous topic.

You had:

```
servers = ["web01", "web02", "db01"]
ips = ["192.168.2.10", "192.168.2.11", "192.168.2.20"]
```

With:

```
for server, ip in zip(servers, ips):
    print(server, ip)
```

`zip()` produces pairs such as:

```
("web01", "192.168.2.10")
("web02", "192.168.2.11")
("db01", "192.168.2.20")
```

Those pairs can be handled like tuples.

So the topics are connected:

```
Lists
  ↓
zip()
  ↓
pairs
  ↓
tuple unpacking
  ↓
server, ip
```

---

# 16. Tuple Methods

Tuples have fewer methods than lists because tuples cannot be modified.

The two important methods are:

### `count()`

Counts occurrences.

```
ports = (80, 443, 80, 8080)

print(ports.count(80))
```

Output:

```
2
```

### `index()`

Returns the position of a value.

```
ports = (80, 443, 8080)

print(ports.index(443))
```

Output:

```
1
```

---

# 17. `len()` With Tuple

You can use `len()`.

```
server = ("web01", "192.168.2.10", 443)

print(len(server))
```

Output:

```
3
```

There are three elements.

---

# 18. Checking an Item

You can use `in`.

```
server = ("web01", "192.168.2.10", 443)

if 443 in server:
    print("HTTPS port found")
```

Output:

```
HTTPS port found
```

---

# 19. Tuple Slicing

Tuples also support slicing.

```
server = ("web01", "192.168.2.10", 443, "production")

print(server[0:2])
```

Output:

```
('web01', '192.168.2.10')
```

Just like lists:

```
list[start:stop]
```

The `stop` index isn't included.

---

# 20. Single-Item Tuple

There is one Python syntax detail worth remembering.

This:

```
server = ("web01")
```

is **not a tuple**.

It is a string inside parentheses.

To create a tuple with one item:

```
server = ("web01",)
```

The comma is important.

You can verify:

```
print(type(server))
```

Output:

```
<class 'tuple'>
```

---

# 21. When Should You Use a Tuple?

Use a tuple when the values form a **fixed sequence or record** and you don't need to modify the tuple itself.

Example:

```
server = ("web01", "192.168.2.10", 443)
```

Good use:

```
Server name
IP
Port
```

as one fixed record.

---

# 22. When Should You NOT Use a Tuple?

If you expect to add or remove servers:

```
servers = ["web01", "web02"]
```

Use a list.

Because you can:

```
servers.append("web03")
```

A tuple would not be appropriate:

```
servers = ("web01", "web02")
```

because you cannot append to it.

---

# 23. List vs Tuple — Practical Decision

Think about the question:

> **Will I need to modify this collection?**

If **yes**:

```
servers = ["web01", "web02"]
```

Use a **list**.

If **no**, and it represents a fixed group/record:

```
server = ("web01", "192.168.2.10", 443)
```

A **tuple** can be appropriate.

Don't choose tuple just because it is "faster" or "more secure." In normal Platform Engineering scripts, the primary reason is usually the **immutability and semantics of fixed data**.

---

# 24. Important Characteristics

Remember these:

|Property|Tuple|
|---|---|
|Ordered|Yes|
|Indexed|Yes|
|Mutable|**No**|
|Duplicate values|Yes|
|Different data types|Yes|
|Supports loops|Yes|
|Supports slicing|Yes|
|Supports unpacking|Yes|

---

# 25. Your Platform Engineering Mental Model

Think of a tuple as a **fixed record**.

For example:

```
                    SERVER RECORD
                         │
             ┌───────────┼───────────┐
             ↓           ↓           ↓
          Name          IP          Port
          web01     192.168.2.10      443
```

Python:

```
server = ("web01", "192.168.2.10", 443)
```

Then:

```
name, ip, port = server
```

gives you the individual fields.

---

# 26. Practice Example

Try to understand this script:

```
servers = (
    ("web01", "192.168.2.10", 80),
    ("web02", "192.168.2.11", 8080),
    ("db01", "192.168.2.20", 5432)
)

for server, ip, port in servers:

    print("Server:", server)
    print("IP:", ip)
    print("Port:", port)

    if port == 5432:
        print("Database server")

    print("----------------")
```

Expected output:

```
Server: web01
IP: 192.168.2.10
Port: 80
----------------

Server: web02
IP: 192.168.2.11
Port: 8080
----------------

Server: db01
IP: 192.168.2.20
Port: 5432
Database server
----------------
```

This one example combines several things you've already learned:

```
Tuple
  ↓
for loop
  ↓
tuple unpacking
  ↓
if
  ↓
comparison
```

## What you should remember

```
server = ("web01", "192.168.2.10", 443)
```

**Tuple = fixed collection of values.**

```
name, ip, port = server
```

**Unpacking = take the tuple values and assign them to variables.**

```
server[0]
```

**Indexing = access an individual value.**

And the key difference:

```
List  → can modify
Tuple → cannot modify
```

The next collection topic after Tuple in your roadmap is **Dictionary**, where we'll move from **position-based data** to **key → value data**, which is extremely important for Python automation and configuration handling.