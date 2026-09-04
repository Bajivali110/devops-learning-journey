
## 1. What is a Set?

A **set** is a collection that stores **unique values**.

```
servers = {"web01", "web02", "web03"}
```

---

## 2. Creating a Set

Use `{}` with values separated by commas:

```
servers = {"app", "db", "web"}
```

Check the type:

```
print(type(servers))
```

Output:

```
<class 'set'>
```

---

## 3. Duplicate Values

A set automatically removes duplicates.

```
server = {"app", "db", "web", "app1", "db"}

print(server)
```

`"db"` appears only once.

```
5 values → 4 unique values
```

---

## 4. Set Order

A set has **no guaranteed order**.

```
server = {"app", "db", "web", "app1"}

print(server)
```

The output order may be different from the order you entered.

**Do not depend on set order.**

---

## 5. Adding a Value

Use `add()`:

```
servers = {"web01", "web02"}

servers.add("web03")

print(servers)
```

---

## 6. Removing a Value

Use `remove()`:

```
servers = {"web01", "web02", "web03"}

servers.remove("web02")

print(servers)
```

---

## 7. Check Whether a Value Exists

Use `in`:

```
servers = {"web01", "web02", "web03"}

print("web01" in servers)
```

Output:

```
True
```

```
print("db01" in servers)
```

Output:

```
False
```

---

## 8. Set Does Not Support Indexing

This does **not** work:

```
servers[0]
```

Unlike a list or tuple, a set does not use indexes.

---

## 9. List vs Set

|Feature|List|Set|
|---|---|---|
|Syntax|`[]`|`{}`|
|Duplicates|Allowed|Not allowed|
|Order|Maintained|Not guaranteed|
|Indexing|Yes|No|
|Add|`append()`|`add()`|
|Remove|`remove()`|`remove()`|

### Simple rule

```
List → ordered values, duplicates allowed

Set → unique values, order not guaranteed
```

---

## 10. Removing Duplicates from a List

A common use of a set:

```
ip_list = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.10",
    "192.168.1.12"
]

unique_ips = set(ip_list)

print(unique_ips)
```

The duplicate IP is removed.

---

## 11. Empty Set

Be careful:

```
empty = {}
```

This creates an **empty dictionary**, not a set.

For an empty set:

```
empty = set()
```

---

## Key Points to Remember

```
Set = collection of unique values

{} with values → Set
set()          → Empty Set

Duplicates → automatically removed
Order      → not guaranteed
Indexing   → not supported

add()      → add value
remove()   → remove value
in         → check whether value exists
```

**Set (`set`) — Complete ✅**