## Point: Comprehensions

### 1. What is a comprehension?

A comprehension is a concise way to create a new collection from an existing collection.

It can be used to:

- Create a new list.
    
- Transform existing values.
    
- Filter values using a condition.
    
- Create dictionaries and sets.
    

Comprehensions combine concepts you already learned: loops, conditions, lists, dictionaries, and sets.

## 2. List comprehension

A list comprehension creates a new list.

### Syntax

```
[expression for item in collection]
```

|Part|Meaning|
|---|---|
|`expression`|Value to add to the new list|
|`item`|Each item from the existing collection|
|`collection`|Existing list or other iterable|

### Example: Convert server names to uppercase

```
servers = ["web01", "web02", "db01"]

uppercase_servers = [server.upper() for server in servers]

print(uppercase_servers)
```

Output:

```
['WEB01', 'WEB02', 'DB01']
```

Explanation:

- `for server in servers` processes each server name.
    
- `server.upper()` converts the current name to uppercase.
    
- The result is added to a new list.
    

### Same example using a normal loop

```
uppercase_servers = []

for server in servers:
    uppercase_servers.append(server.upper())
```

Both methods produce the same result. Comprehensions provide a shorter way to write simple collection-processing logic.

## 3. List comprehension with a condition

A comprehension can include an `if` condition to filter values.

### Syntax

```
[expression for item in collection if condition]
```

### Example: Find high CPU values

```
cpu_usage = [25, 90, 45, 88, 60]

high_cpu = [cpu for cpu in cpu_usage if cpu > 80]

print(high_cpu)
```

Output:

```
[90, 88]
```

Explanation:

- Python checks each value in `cpu_usage`.
    
- `if cpu > 80` checks whether the value is greater than 80.
    
- Only matching values are added to `high_cpu`.
    

This is useful when filtering monitoring results.

## 4. Filter server names

```
servers = ["web01", "db01", "web02", "db02", "app01"]

web_servers = [
    server for server in servers
    if server.startswith("web")
]

print(web_servers)
```

Output:

```
['web01', 'web02']
```

Explanation:

- `server.startswith("web")` checks whether the name begins with `"web"`.
    
- Only matching server names are included in the new list.
    

## 5. Transform values using a calculation

A comprehension can calculate a new value for every item.

```
disk_usage = [20, 50, 75, 90]

disk_percentages = [usage / 200 * 100 for usage in disk_usage]

print(disk_percentages)
```

Output:

```
[10.0, 25.0, 37.5, 45.0]
```

Explanation:

- Each value represents disk usage in GB.
    
- The example assumes the disk size is 200 GB.
    
- `usage / 200 * 100` calculates the percentage.
    
- Each calculated percentage is added to the new list.
    

## 6. Transform values and filter them

You can combine a transformation and a condition.

```
services = ["nginx", "redis", "postgresql", "node"]

database_services = [
    service.upper()
    for service in services
    if service == "postgresql"
]

print(database_services)
```

Output:

```
['POSTGRESQL']
```

Explanation:

1. Process each service.
    
2. Check whether it is `"postgresql"`.
    
3. If it matches, convert it to uppercase.
    
4. Add the transformed value to the new list.
    

## 7. Extract values from dictionaries

Comprehensions can process dictionaries stored inside a list.

```
servers = [
    {"name": "web01", "ip": "192.168.1.10"},
    {"name": "web02", "ip": "192.168.1.11"},
    {"name": "db01", "ip": "192.168.1.20"}
]

server_names = [server["name"] for server in servers]

print(server_names)
```

Output:

```
['web01', 'web02', 'db01']
```

Explanation:

- `servers` is a list of dictionaries.
    
- `server["name"]` retrieves the name from each dictionary.
    
- The names are collected into a new list.
    

## 8. Filter dictionaries using a condition

```
servers = [
    {"name": "web01", "status": "running"},
    {"name": "web02", "status": "stopped"},
    {"name": "db01", "status": "running"}
]

running_servers = [
    server["name"]
    for server in servers
    if server["status"] == "running"
]

print(running_servers)
```

Output:

```
['web01', 'db01']
```

Explanation:

- `server["status"] == "running"` checks the server's status.
    
- Only running servers are selected.
    
- The comprehension returns their names.
    

## 9. Comprehension with `range()`

You can use `range()` inside a comprehension.

```
numbers = [number for number in range(1, 6)]

print(numbers)
```

Output:

```
[1, 2, 3, 4, 5]
```

You can also calculate squares:

```
squares = [number ** 2 for number in range(1, 6)]

print(squares)
```

Output:

```
[1, 4, 9, 16, 25]
```

Explanation:

- `range(1, 6)` produces numbers from 1 through 5.
    
- `number ** 2` calculates the square of each number.
    
- The results are collected in a list.
    

## 10. Dictionary comprehension

A dictionary comprehension creates a dictionary.

### Syntax

```
{key_expression: value_expression for item in collection}
```

### Example

```
servers = ["web01", "web02", "db01"]

server_lengths = {
    server: len(server)
    for server in servers
}

print(server_lengths)
```

Output:

```
{'web01': 5, 'web02': 5, 'db01': 4}
```

Explanation:

- Each server name becomes a dictionary key.
    
- `len(server)` becomes its value.
    
- The result is a dictionary of server names and their lengths.
    

## 11. Set comprehension

A set comprehension creates a set of unique values.

```
environments = [
    "production",
    "testing",
    "production",
    "development"
]

unique_environments = {
    environment for environment in environments
}

print(unique_environments)
```

The result contains:

```
{'production', 'testing', 'development'}
```

Explanation:

- Each environment is added to a set.
    
- Duplicate values are automatically removed.
    
- Set order is not guaranteed.
    

## 12. Platform Engineering example: Find servers with high CPU

```
servers = [
    {"name": "web01", "cpu": 45},
    {"name": "web02", "cpu": 92},
    {"name": "db01", "cpu": 85},
    {"name": "app01", "cpu": 30}
]

high_cpu_servers = [
    server["name"]
    for server in servers
    if server["cpu"] > 80
]

print(high_cpu_servers)
```

Output:

```
['web02', 'db01']
```

Explanation:

- The data contains server names and CPU usage.
    
- The condition selects servers with CPU usage above 80.
    
- The result contains only their names.
    

This pattern can be used to filter monitoring or inventory data.

## 13. When should you use comprehensions?

Use a comprehension when:

- You need to create a new collection.
    
- You want to transform values.
    
- You need to filter values with a simple condition.
    
- The result is easy to understand at a glance.
    

Use a normal loop when:

- You have many conditions.
    
- You need to perform several actions per item.
    
- The comprehension becomes difficult to read.
    

Important: A shorter expression is not automatically better. Readability is more important than reducing the number of lines.

## 14. Quick reference

|Requirement|Example|
|---|---|
|Create a list|`[x for x in values]`|
|Transform values|`[x.upper() for x in values]`|
|Filter values|`[x for x in values if x > 80]`|
|Filter and transform|`[x.upper() for x in values if x == "postgresql"]`|
|Extract dictionary values|`[server["name"] for server in servers]`|
|Create a dictionary|`{x: len(x) for x in values}`|
|Create a set|`{x for x in values}`|

### Main point to remember

```
[expression for item in collection if condition]
```

Read it as:

> For each item in the collection, check the condition. If it matches, calculate the expression and add the result to the new list.

Comprehensions are useful for compact data processing, especially when working with server inventories, monitoring values, and structured infrastructure data.