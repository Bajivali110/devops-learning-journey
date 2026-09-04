
## 1. Output — `print()`

Used to **display information** on the terminal.

```
print("Hello")
```

Output:

```
Hello
```

Print a variable:

```
server = "web01"

print(server)
```

Print multiple values:

```
server = "web01"
port = 22

print(server, port)
```

---

## 2. Input — `input()`

Used to **take input from the user** through the terminal.

```
name = input("Enter your name: ")

print(name)
```

Example:

```
Enter your name: Baji
Baji
```

---

## 3. Important: `input()` Returns String

Even if the user enters a number:

```
port = input("Enter port: ")
```

If you enter:

```
22
```

Python stores it as:

```
"22"
```

So:

```
print(type(port))
```

gives:

```
<class 'str'>
```

---

## 4. Convert Input When Required

For integer:

```
port = int(input("Enter port: "))
```

For float:

```
cpu_usage = float(input("Enter CPU usage: "))
```

---

## 5. Practical Example

```
server = input("Enter server name: ")
port = int(input("Enter port: "))

print("Server:", server)
print("Port:", port)
```

Example:

```
Enter server name: web01
Enter port: 22

Server: web01
Port: 22
```

---

## Key Points

```
print()  → displays output
input()  → takes user input

input() always returns str by default.

int(input())   → integer
float(input()) → float
```

### Simple flow

```
User
 ↓
input()
 ↓
variable
 ↓
process
 ↓
print()
 ↓
Output
```

**Input / Output — Complete ✅**

