
## 1. What is a Dictionary?

A dictionary stores data as **key → value** pairs.

```
database_server = {
    "name": "databaseserver",
    "env": "prod",
    "port": 2023,
    "ip": "192.168.2.1"
}
```

---

## 2. Key

A **key** identifies the data.

```
name
env
port
ip
```

Example:

```
database_server["name"]
```

`"name"` is the **key**.

---

## 3. Value

A **value** is the actual data stored for a key.

```
name → databaseserver
env  → prod
port → 2023
ip   → 192.168.2.1
```

---

## 4. Item

An **item** is the complete key + value pair.

```
"name": "databaseserver"
"env": "prod"
"port": 2023
"ip": "192.168.2.1"
```

---

## 5. Access a Value

```
print(database_server["name"])
print(database_server["ip"])
```

---

## 6. Add a New Key

```
database_server["username"] = "admin"
```

If the key doesn't exist, it is added.

---

## 7. Update a Value

```
database_server["env"] = "uat"
```

If the key already exists, its value is updated.

---

## 8. Remove a Key

```
database_server.pop("port")
```

This removes the `"port"` key and its value.

---

## 9. Check if a Key Exists

```
print("ip" in database_server)
```

Output:

```
True
```

For a key that doesn't exist:

```
print("password" in database_server)
```

Output:

```
False
```

---

## 10. Get Keys

```
database_server.keys()
```

Returns all keys.

```
name
env
port
ip
```

---

## 11. Get Values

```
database_server.values()
```

Returns all values.

```
databaseserver
prod
2023
192.168.2.1
```

---

## 12. Get Items

```
database_server.items()
```

Returns all **key + value pairs**.

```
name → databaseserver
env  → prod
port → 2023
ip   → 192.168.2.1
```

---

## Simple Memory

```
Dictionary
    │
    ├── Key     → identifies data
    │
    ├── Value   → actual data
    │
    └── Item    → key + value
```

### Important methods

```
dictionary["key"]   → access value
dictionary["key"] = value → add/update
pop("key")          → remove
keys()              → all keys
values()            → all values
items()             → keys + values
"key" in dictionary → check key
```

**Dictionary (`dict`) — Basic concepts complete ✅**

Next in the data-types sequence is **Set (`set`)**.

