
## Python `str` — Production-Focused Notes

A **string (`str`)** is an immutable sequence of characters used to store text.

```
name = "baji"
server = "prod-db-01"
message = "Deployment completed successfully"
```

Check the type:

```
print(type(name))
```

Output:

```
<class 'str'>
```

---

# 1. Creating Strings

### Single quotes

```
name = 'baji'
```

### Double quotes

```
name = "baji"
```

### Multi-line string

```
message = """Deployment completed.
Application is running.
No errors detected."""
```

For normal production code, use single or double quotes consistently. Triple quotes are mainly useful for multi-line text/docstrings.

---

# 2. String Indexing

Every character has a position starting from `0`.

```
server = "prod01"
```

```
p r o d 0 1
0 1 2 3 4 5
```

```
print(server[0])
print(server[3])
```

Output:

```
p
d
```

### Negative indexing

```
print(server[-1])
print(server[-2])
```

Output:

```
1
0
```

Useful when you need the last character without knowing the string length.

---

# 3. String Slicing

Syntax:

```
string[start:stop]
```

`stop` is **not included**.

```
server = "prod01"

print(server[0:4])
```

Output:

```
prod
```

Other examples:

```
print(server[:4])    # prod
print(server[4:])    # 01
print(server[:])     # prod01
print(server[-2:])   # 01
```

---

# 4. String Immutability — VERY IMPORTANT

Strings cannot be modified directly.

This is invalid:

```
server = "prod01"
server[0] = "P"
```

Python gives:

```
TypeError: 'str' object does not support item assignment
```

Instead, create a new string:

```
server = "Prod01"
```

Or:

```
server = "prod01"
server = "P" + server[1:]
```

This concept becomes important when processing configuration files, logs, URLs, usernames, etc.

---

# 5. String Length

Use `len()`:

```
server = "prod01"

print(len(server))
```

Output:

```
6
```

Production example:

```
hostname = input("Enter hostname: ")

if len(hostname) == 0:
    print("Hostname cannot be empty")
```

Better:

```
if not hostname:
    print("Hostname cannot be empty")
```

---

# 6. Concatenation

Joining strings using `+`:

```
environment = "dev"
server = "backend"

result = environment + "-" + server

print(result)
```

Output:

```
dev-backend
```

For many pieces of text, prefer f-strings instead of excessive `+`.

---

# 7. f-Strings ⭐

One of the most important ways to construct dynamic strings.

```
environment = "dev"
server = "backend01"

message = f"Deploying {server} to {environment}"

print(message)
```

Output:

```
Deploying backend01 to dev
```

Multiple variables:

```
server = "db01"
port = 5432
status = "running"

message = f"Server={server}, Port={port}, Status={status}"

print(message)
```

### Production example

```
service = "efimo-be"
port = 3023

print(f"Starting {service} on port {port}")
```

---

# 8. `str()` Conversion

Convert another datatype into a string:

```
port = 3023

port_text = str(port)

print(type(port_text))
```

Output:

```
<class 'str'>
```

Important:

```
port = 3023

print("Port: " + str(port))
```

Without `str()`:

```
print("Port: " + port)
```

you get a `TypeError`.

With f-strings, explicit conversion is usually unnecessary:

```
print(f"Port: {port}")
```

---

# 9. `upper()` and `lower()`

```
environment = "Dev"

print(environment.upper())
print(environment.lower())
```

Output:

```
DEV
dev
```

Useful for normalization:

```
environment = input("Environment: ").strip().lower()

if environment == "prod":
    print("Production environment")
```

---

# 10. `strip()` ⭐

Removes whitespace from the beginning and end.

```
name = "   baji   "

print(name.strip())
```

Output:

```
baji
```

Very useful when reading:

- user input
- configuration files
- command output
- CSV/text files
- environment variables

Example:

```
server = input("Server name: ").strip()
```

---

# 11. `lstrip()` and `rstrip()`

```
text = "   hello   "

print(text.lstrip())
print(text.rstrip())
```

`lstrip()` → removes from left.

`rstrip()` → removes from right.

---

# 12. `replace()`

Replace part of a string.

```
url = "http://172.18.2.29:3002"

new_url = url.replace("172.18.2.29:3002", "172.18.2.30:3024")

print(new_url)
```

Output:

```
http://172.18.2.30:3024
```

This is directly relevant to your deployment work.

**Important:** `replace()` does not modify the original string.

```
url = "http://old-server:3000"

url.replace("old-server", "new-server")

print(url)
```

Still:

```
http://old-server:3000
```

You must assign the result:

```
url = url.replace("old-server", "new-server")
```

---

# 13. `split()` ⭐

Break a string into a list.

```
servers = "server01,server02,server03"

result = servers.split(",")

print(result)
```

Output:

```
['server01', 'server02', 'server03']
```

Production example:

```
line = "ERROR,2026-09-02,Database connection failed"

parts = line.split(",")

print(parts)
```

---

# 14. `join()` ⭐

The opposite of `split()`.

```
servers = ["server01", "server02", "server03"]

result = ",".join(servers)

print(result)
```

Output:

```
server01,server02,server03
```

Another example:

```
parts = ["2026-09-02", "16:30:00", "ERROR"]

log_line = " | ".join(parts)

print(log_line)
```

Output:

```
2026-09-02 | 16:30:00 | ERROR
```

---

# 15. `startswith()`

Check whether a string starts with something.

```
url = "https://example.com"

print(url.startswith("https"))
```

Output:

```
True
```

Production example:

```
filename = "production_backup.bak"

if filename.startswith("production"):
    print("Production backup")
```

---

# 16. `endswith()`

Check the ending.

```
filename = "database_backup.bak"

if filename.endswith(".bak"):
    print("SQL backup file")
```

Very useful when processing files.

---

# 17. `find()`

Find the position of text.

```
text = "Deployment completed successfully"

position = text.find("completed")

print(position)
```

If found, it returns the index.

If not found:

```
position = text.find("failed")
print(position)
```

Output:

```
-1
```

---

# 18. `in` — Search Text ⭐

Often cleaner than `find()`.

```
message = "Deployment completed successfully"

if "completed" in message:
    print("Deployment successful")
```

For absence:

```
if "error" not in message.lower():
    print("No error found")
```

For simple existence checks, prefer `in` over `find()`.

---

# 19. `count()`

Count occurrences:

```
text = "error error warning error"

print(text.count("error"))
```

Output:

```
3
```

---

# 20. `isalpha()`

Checks whether all characters are alphabetic.

```
value = "hello"

print(value.isalpha())
```

```
True
```

But:

```
value = "hello123"

print(value.isalpha())
```

```
False
```

---

# 21. `isdigit()`

Checks whether all characters are digits.

```
port = "3023"

print(port.isdigit())
```

Output:

```
True
```

Important:

```
port = 3023
```

is an `int`, not a string.

```
print(port.isdigit())
```

will fail because `isdigit()` is a string method.

---

# 22. `isalnum()`

Alphabet + numbers only:

```
value = "server123"

print(value.isalnum())
```

Output:

```
True
```

Hyphen causes:

```
"server-123".isalnum()
```

to return:

```
False
```

---

# 23. `isupper()` / `islower()`

```
text = "ERROR"

print(text.isupper())
```

```
True
```

```
text = "error"

print(text.islower())
```

```
True
```

---

# 24. `casefold()` — Case-Insensitive Normalization

For serious text comparison, `casefold()` is stronger than `lower()` for Unicode text.

```
environment = "PROD"

if environment.casefold() == "prod":
    print("Production")
```

For normal infrastructure values such as `dev`, `test`, `prod`, `lower()` is generally sufficient.

---

# 25. `removeprefix()` and `removesuffix()`

Python 3.9+:

```
filename = "backup_database.bak"

print(filename.removeprefix("backup_"))
```

Output:

```
database.bak
```

And:

```
filename = "database_backup.bak"

print(filename.removesuffix(".bak"))
```

Output:

```
database_backup
```

These are preferable to `replace()` when you specifically want to remove a prefix/suffix.

---

# 26. Escape Characters

New line:

```
message = "Line1\nLine2"
```

Output:

```
Line1
Line2
```

Tab:

```
message = "Server:\tprod01"
```

Quotes:

```
message = "He said \"hello\""
```

Backslash:

```
path = "C:\\Users\\baji"
```

---

# 27. Raw Strings

Useful for Windows paths and regular expressions.

```
path = r"C:\Users\baji\Documents"
```

Without worrying about escaping every backslash.

---

# 28. Membership + Normalization — Production Pattern

A common production pattern:

```
environment = input("Enter environment: ").strip().lower()

if environment in ("dev", "test", "prod"):
    print(f"Valid environment: {environment}")
else:
    print("Invalid environment")
```

This is much better than:

```
if environment == "dev":
    ...
elif environment == "test":
    ...
elif environment == "prod":
    ...
```

when you only need membership validation.

---

# 29. Strings + Numbers

This is a common beginner mistake:

```
server = "server01"
port = 3023

result = server + ":" + port
```

❌ Error.

Correct:

```
result = server + ":" + str(port)
```

Or preferably:

```
result = f"{server}:{port}"
```

Output:

```
server01:3023
```

---

# 30. Useful String Methods to Memorize

Don't try to memorize every string method.

For your **Platform Engineering / DevOps work**, prioritize these:

|Method / Operation|Purpose|
|---|---|
|`len()`|String length|
|`strip()`|Remove surrounding whitespace|
|`lower()`|Normalize lowercase|
|`upper()`|Convert uppercase|
|`replace()`|Replace text|
|`split()`|String → list|
|`join()`|List → string|
|`startswith()`|Check beginning|
|`endswith()`|Check ending|
|`find()`|Find position|
|`in`|Check whether text exists|
|`count()`|Count occurrences|
|`isdigit()`|Check numeric string|
|`isalpha()`|Check alphabetic string|
|`isalnum()`|Check letters/numbers|
|`removeprefix()`|Remove prefix|
|`removesuffix()`|Remove suffix|
|`str()`|Convert value to string|
|f-string|Build dynamic text|

### The most important 8 for you

If I were training you for actual automation work, I'd make you become fluent with:

```
strip()
lower()
replace()
split()
join()
startswith()
endswith()
f"..."
```

Because these appear constantly when processing **server names, IPs, ports, URLs, configuration values, log output, Git output, command output, and environment variables**.eeeereesssegh