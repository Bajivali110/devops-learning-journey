
# Python Comments — Detailed Notes

Comments are used to **explain code, document decisions, and temporarily disable code**. Python ignores comments during execution.

---

## 1. Single-Line Comments

Use `#`.

```
# Server name
server_name = "web01"

print(server_name)
```

Everything after `#` on that line is a comment.

### Output

```
web01
```

---

## 2. Comment After Code

A comment can be placed after a statement.

```
server_port = 8080  # Application port
print(server_port)
```

The Python interpreter executes:

```
server_port = 8080
```

and ignores:

```
# Application port
```

---

## 3. Commenting Multiple Lines

Python does not have a dedicated multi-line comment syntax.

The normal approach is to use `#` on every line:

```
# Check server status
# Check CPU usage
# Check memory usage
# Display server information
```

You can also comment a block of code:

```
# server = "web01"
# port = 8080
# print(server)
# print(port)
```

None of these lines will execute.

---

## 4. Temporarily Disable Code

This is useful during development and troubleshooting.

```
server = "web01"

# print(server)

print("Application started")
```

Output:

```
Application started
```

You can uncomment the line later when you want it to execute again.

---

# 5. Comments vs Code

Consider:

```
# Store the server name
server = "web01"

# Store the application port
port = 8080

print(server)
print(port)
```

Python sees the executable statements as:

```
server = "web01"
port = 8080

print(server)
print(port)
```

The comments are only for humans.

---

# 6. Good Comments

A good comment should explain something that isn't immediately obvious from the code.

### Less useful

```
cpu = 80  # CPU is 80
```

The code already tells us that.

### More useful

```
cpu = 80  # Alert threshold for this application
```

The comment gives additional information.

---

# 7. Comments for Production Code

When you're writing scripts for system administration or automation, comments can explain:

- Why something is being done
- What a configuration value represents
- Important assumptions
- Why a particular command or condition exists
- Steps in a larger operation

Example:

```
# Check whether the application server is responding
server_status = "UP"

if server_status == "UP":
    print("Server is healthy")
```

The comment explains the **purpose** of the operation.

---

# 8. Comments Inside Conditions

```
cpu = 85

# Trigger an alert when CPU exceeds the threshold
if cpu > 80:
    print("High CPU usage")
```

Output:

```
High CPU usage
```

---

# 9. Comments Inside Loops

```
servers = ["web01", "web02", "db01"]

# Check each server
for server in servers:
    print(server)
```

Output:

```
web01
web02
db01
```

---

# 10. Comments in Functions

```
def check_server():
    # Perform server health check
    print("Checking server")


check_server()
```

Comments can make the purpose of a function clearer.

---

# 11. Commenting Code During Troubleshooting

This is particularly useful when debugging.

Suppose you have:

```
server = "web01"
port = 8080

print(server)
print(port)
```

You temporarily don't want to print the port:

```
server = "web01"
port = 8080

print(server)
# print(port)
```

Now only `server` is printed.

---

# 12. Shortcut in VS Code

If you are using VS Code, you don't have to manually type `#` for every line.

Select the lines and press:

```
Ctrl + /
```

For example, select:

```
server = "web01"
port = 8080
print(server)
```

Press:

```
Ctrl + /
```

and VS Code converts them to:

```
# server = "web01"
# port = 8080
# print(server)
```

Press `Ctrl + /` again to uncomment them.

---

# 13. Comments Are Not Executed

This:

```
# print("Hello")
```

produces no output.

But:

```
print("Hello")
```

produces:

```
Hello
```

So:

```
# → Python ignores the line/comment
```

---

# 14. `#` Inside a String Is NOT a Comment

This is important.

```
message = "# This is not a comment"

print(message)
```

Output:

```
# This is not a comment
```

Here `#` is inside a string, so Python treats it as normal text.

Compare:

```
# This is a comment
```

with:

```
message = "# This is text"
```

They are completely different.

---

# 15. Comments and Indentation

Comments can appear inside indented blocks.

```
server_running = True

if server_running:
    # Server is available
    print("Server is UP")
```

The comment doesn't affect the indentation or execution of the program.

---

# 16. What About Triple Quotes?

You may see this:

```
"""
This looks like
a multi-line comment.
"""
```

But technically, this is **not a Python comment**.

It is a multi-line string literal.

Python allows it to appear by itself, but you should **not use triple-quoted strings as your normal commenting mechanism**.

Use:

```
# Line 1
# Line 2
# Line 3
```

For documentation inside functions, classes, and modules, Python uses **docstrings**, which are a different concept.

Example:

```
def check_server():
    """Check the server status."""
    print("Server is UP")
```

The string immediately inside the function is a **docstring**, not a normal comment.

---

# 17. Comments vs Docstrings

|Feature|Comment|Docstring|
|---|---|---|
|Syntax|`#`|`"""..."""`|
|Purpose|Explain code|Document functions/classes/modules|
|Executed?|No|Stored as documentation|
|Can be accessed at runtime?|No|Yes|
|Example|`# Check server`|`"""Check server status."""`|

For now, remember:

```
# Normal comment
```

and:

```
def test():
    """Documentation for the function."""
```

---

# 18. Practical Server Script Example

```
# Server configuration
server_name = "web01"
server_port = 8080

# Current server status
server_status = "UP"

# Display server information
print("Server:", server_name)
print("Port:", server_port)
print("Status:", server_status)
```

Output:

```
Server: web01
Port: 8080
Status: UP
```

The comments make the script easier to understand when it becomes larger.

---

# Quick Revision Notes

```
Python Comments
```

### Single line

```
# This is a comment
```

### After code

```
port = 8080  # Application port
```

### Multiple lines

```
# First line
# Second line
# Third line
```

### Temporarily disable code

```
# print("Test")
```

### VS Code shortcut

```
Ctrl + /
```

### Important distinction

```
# Comment
```

```
"# Text containing #"
```

The first is a comment; the second is a string.

### Don't use this as normal comments

```
"""
This is technically a string,
not a comment.
"""
```

### Use docstrings for documentation

```
def check_server():
    """Check server status."""
    pass
```

---

## One-line definition to remember

> **A Python comment is text beginning with `#` that is ignored by Python and is used to explain or temporarily disable code.**