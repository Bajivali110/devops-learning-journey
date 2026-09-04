
## 1. What is a Tuple?

A **tuple** is an ordered collection of multiple values.

```
machine = ("desktop", "cpu", "hard_drive")
```

Check the type:

```
print(type(machine))
```

Output:

```
<class 'tuple'>
```

---

## 2. Tuple Indexing

Index starts from **0**.

```
machine = ("desktop", "cpu", "hard_drive")

print(machine[0])  # desktop
print(machine[1])  # cpu
print(machine[2])  # hard_drive
```

Negative indexing:

```
machine[-1]  # hard_drive
```

---

## 3. Tuple Slicing

Slicing gets a range of values.

```
machine = ("desktop", "cpu", "hard_drive")

print(machine[0:2])
```

Output:

```
('desktop', 'cpu')
```

Important:

```
machine[0:2]
       ↑ ↑
     start end
```

The **end index is not included**.

So:

```
[0:1] → desktop
[0:2] → desktop, cpu
[0:3] → desktop, cpu, hard_drive
```

---

## 4. Tuple is Immutable ⭐

**Immutable** means you cannot change the elements after creating the tuple.

This gives an error:

```
machine = ("desktop", "cpu", "hard_drive")

machine[1] = "ram"
```

Error:

```
TypeError: 'tuple' object does not support item assignment
```

If you need to modify values, use a **list** instead.

```
machine = ["desktop", "cpu", "hard_drive"]

machine[1] = "ram"
```

---

## 5. Tuple Unpacking ⭐

You can assign tuple values to separate variables.

```
machine = ("desktop", "cpu", "hard_drive")

device, processor, storage = machine

print(device)
print(processor)
print(storage)
```

Output:

```
desktop
cpu
hard_drive
```

Think:

```
machine
   ↓
("desktop", "cpu", "hard_drive")
    ↓          ↓          ↓
 device    processor    storage
```

---

## 6. `len()`

`len()` returns the number of elements.

```
machine = ("desktop", "cpu", "hard_drive")

print(len(machine))
```

Output:

```
3
```

---

## 7. `in`

Use `in` to check whether a value exists.

```
machine = ("desktop", "cpu", "hard_drive")

print("cpu" in machine)
```

Output:

```
True
```

---

## 8. Tuple Methods

### `count()`

Counts occurrences:

```
values = ("cpu", "ram", "cpu")

print(values.count("cpu"))
```

Output:

```
2
```

### `index()`

Returns the position of a value:

```
machine = ("desktop", "cpu", "hard_drive")

print(machine.index("cpu"))
```

Output:

```
1
```

---

## 9. List vs Tuple

|List|Tuple|
|---|---|
|`[]`|`()`|
|Mutable|Immutable|
|Can change|Cannot change|
|More modification methods|Fewer methods|

Example:

```
# List
servers = ["web01", "web02"]

# Tuple
server = ("web01", "192.168.1.10", 22)
```

### Simple rule

```
Need to change values → List

Values should remain fixed → Tuple
```

---

## 10. Important Points to Remember

```
Tuple = ordered collection

() → tuple

Index starts at 0.

Tuple is immutable.

tuple[0]       → access one element
tuple[0:2]     → slice elements
len(tuple)     → number of elements
"value" in tuple → check existence

count()        → count a value
index()        → find position

Tuple unpacking → assign tuple values to variables
```

### Most important example

```
machine = ("desktop", "cpu", "hard_drive")

device, processor, storage = machine

print(device)
print(processor)
print(storage)
```

**Tuple (`tuple`) — Complete ✅**

