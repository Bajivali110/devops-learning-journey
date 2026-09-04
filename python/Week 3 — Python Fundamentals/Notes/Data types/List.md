
## What is a List?

A list is a collection used to store **multiple values in one variable**.

```
servers = ["web01", "web02", "web03"]
```

Check type:

```
print(type(servers))
```

Output:

```
<class 'list'>
```

---

## List Index

List indexing starts from **0**.

```
servers = ["web01", "web02", "web03"]

print(servers[0])  # web01
print(servers[1])  # web02
print(servers[2])  # web03
```

Negative indexing:

```
servers[-1]  # last item
```

---

## Change an Element

Lists are **mutable**, so elements can be changed.

```
servers = ["web01", "web02", "web03"]

servers[1] = "web04"

print(servers)
```

Output:

```
['web01', 'web04', 'web03']
```

---

## Add Elements

### `append()`

Adds an item to the end:

```
servers.append("web04")
```

### `insert()`

Adds an item at a specific position:

```
servers.insert(1, "web02")
```

---

## Remove Elements

### `remove()`

Removes an item by value:

```
servers.remove("web02")
```

### `pop()`

Removes an item by index:

```
servers.pop(1)
```

Without an index, `pop()` removes the last item:

```
servers.pop()
```

---

## List Length

Use `len()`:

```
servers = ["web01", "web02", "web03"]

print(len(servers))
```

Output:

```
3
```

---

## Check if an Item Exists

Use `in`:

```
print("web01" in servers)
```

Output:

```
True
```

Example:

```
print("db01" in servers)
```

Output:

```
False
```

---

## List Slicing

Get part of a list:

```
servers = ["web01", "web02", "web03", "web04"]

print(servers[0:2])
```

Output:

```
['web01', 'web02']
```

Format:

```
list[start:end]
```

The `end` index is **not included**.

---

## Practical Examples

### Server names

```
servers = ["web01", "web02", "web03"]
```

### Server IPs

```
server_ips = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12"
]
```

### Ports

```
server_ports = [22, 80, 443]
```

---

## Important List Methods

|Method / Function|Purpose|
|---|---|
|`append()`|Add item at the end|
|`insert()`|Add item at a specific position|
|`remove()`|Remove by value|
|`pop()`|Remove by index|
|`len()`|Number of items|
|`in`|Check whether item exists|

---

## Key Points

```
List = collection of multiple values

Index starts from 0.

list[0]   → first item
list[-1]  → last item

append()  → add at end
insert()  → add at position
remove()  → remove by value
pop()     → remove by index
len()     → number of items
in        → check item existence

Lists are mutable.
```

### Basic Example

```
servers = ["web01", "web02", "web03"]

servers.append("web04")
servers[0] = "app01"

print(servers)
print(len(servers))
print("web02" in servers)
```

**List (`list`) — Complete ✅**

