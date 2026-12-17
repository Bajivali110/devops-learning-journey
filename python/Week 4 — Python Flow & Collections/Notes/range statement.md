
# Python Week 4 — `range()`

## 1. What is `range()`?

`range()` is a built-in Python function used to generate a **sequence of numbers**.

It is commonly used with a `for` loop when you want to:

- Repeat something a specific number of times
- Generate numbers for iteration
- Control how many times a monitoring/checking operation runs

Basic example:

```
for i in range(5):
    print(i)
```

Output:

```
0
1
2
3
4
```

---

## 2. What does `range(5)` mean?

```
range(5)
```

means:

> Generate numbers starting from `0` and stop **before `5`**.

So:

```
0
1
2
3
4
```

There are **5 numbers**, not 6.

### Important rule

```
range(5)
```

starts at `0` and ends at `4`.

---

## 3. Why does Python start from `0`?

Python uses **zero-based indexing** in many places.

For example:

```
servers = ["web01", "web02", "web03"]
```

The positions are:

```
Position 0 → web01
Position 1 → web02
Position 2 → web03
```

You don't need to worry about the deeper reason yet. Just remember:

> By default, `range()` starts from `0`.

---

# 4. `range()` With `for`

The common syntax is:

```
for i in range(5):
    print(i)
```

Here:

```
for       → loop keyword
i         → loop variable
range(5)  → generates the numbers
```

Python effectively does:

```
i = 0 → execute loop
i = 1 → execute loop
i = 2 → execute loop
i = 3 → execute loop
i = 4 → execute loop
       ↓
      stop
```

---

# 5. What is `i`?

`i` is just a **variable**.

For example:

```
for i in range(5):
    print(i)
```

You could also write:

```
for number in range(5):
    print(number)
```

Both work.

For your Platform Engineering scripts, descriptive names can sometimes be clearer:

```
for check_number in range(5):
    print(check_number)
```

---

# 6. Real Example — CPU Monitoring

You already used this:

```
import psutil

for i in range(5):
    cpu = psutil.cpu_percent(interval=1)
    print("CPU Usage:", cpu, "%")
```

Here `range(5)` tells Python:

> Perform the CPU measurement **5 times**.

The execution is:

```
Check 1 → CPU measurement
Check 2 → CPU measurement
Check 3 → CPU measurement
Check 4 → CPU measurement
Check 5 → CPU measurement
              ↓
            STOP
```

This is a useful pattern for testing a monitoring script.

---

# 7. Why `range()` Is Useful in Platform Engineering

Imagine you want to check something repeatedly.

For example:

```
Check CPU 5 times
Check RAM 10 times
Check an API 20 times
Check a service 30 times
```

Instead of manually repeating the code, you can use:

```
for i in range(5):
```

The number inside `range()` controls how many iterations happen.

---

# 8. `range(start, stop)`

You can specify where to start.

```
for i in range(1, 6):
    print(i)
```

Output:

```
1
2
3
4
5
```

Here:

```
start = 1
stop  = 6
```

Remember:

> The `stop` value is **not included**.

So:

```
range(1, 6)
```

produces:

```
1 2 3 4 5
```

---

# 9. `range(start, stop, step)`

You can also specify how much the number should increase each time.

```
for i in range(0, 10, 2):
    print(i)
```

Output:

```
0
2
4
6
8
```

Here:

```
start → 0
stop  → 10
step  → 2
```

So Python does:

```
0
 ↓ +2
2
 ↓ +2
4
 ↓ +2
6
 ↓ +2
8
 ↓ +2
10 → STOP
```

`10` isn't printed because the stop value is excluded.

---

# 10. Negative Step

You can also count backwards.

```
for i in range(5, 0, -1):
    print(i)
```

Output:

```
5
4
3
2
1
```

Here:

```
start → 5
stop  → 0
step  → -1
```

---

# 11. `range()` Does Not Mean "Run This Code"

This is important.

`range()` itself generates a sequence of numbers.

```
range(5)
```

represents:

```
0, 1, 2, 3, 4
```

The `for` loop uses those values to control repetition:

```
for i in range(5):
    print("Checking")
```

So:

```
range() → provides the sequence
for     → uses the sequence to repeat the code
```

---

# 12. `range()` + `if`

You can combine `range()` with the conditions you already learned.

Example:

```
for i in range(5):

    if i == 3:
        print("Special check")

    print("Check:", i)
```

Output:

```
Check: 0
Check: 1
Check: 2
Special check
Check: 3
Check: 4
```

This shows how your concepts start connecting:

```
range
  ↓
for
  ↓
if
```

---

# 13. `range()` + `break`

You have already learned `break`.

They can work together:

```
for i in range(10):

    print("Check:", i)

    if i == 4:
        break
```

Output:

```
Check: 0
Check: 1
Check: 2
Check: 3
Check: 4
```

Although `range(10)` could provide 10 iterations, `break` stops the loop at `4`.

So:

```
range() → maximum possible iterations
break   → can stop earlier
```

---

# 14. `range()` + `continue`

You also learned `continue`.

```
for i in range(5):

    if i == 2:
        continue

    print("Check:", i)
```

Output:

```
Check: 0
Check: 1
Check: 3
Check: 4
```

The iteration where `i == 2` is skipped.

---

# 15. Important Difference: `range()` vs `list`

You might manually create:

```
numbers = [0, 1, 2, 3, 4]
```

and loop through it:

```
for number in numbers:
    print(number)
```

Or generate the numbers with:

```
for number in range(5):
    print(number)
```

Both can produce:

```
0
1
2
3
4
```

But `range()` is convenient when you simply need a sequence of numbers for iteration.

---

# 16. Real-Time Monitoring Pattern

A simple monitoring test could be:

```
import psutil
import time

for check_number in range(5):

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    print("Check:", check_number + 1)
    print("CPU:", cpu, "%")
    print("Memory:", memory.percent, "%")
    print("----------------")

    time.sleep(1)
```

This means:

```
Run monitoring
      ↓
5 iterations
      ↓
Get CPU
Get memory
      ↓
Print results
      ↓
Wait
      ↓
Next iteration
```

This is a good example of combining what you have already learned:

```
psutil
  ↓
CPU/RAM information

range()
  ↓
number of checks

for
  ↓
repeat monitoring

time.sleep()
  ↓
wait between checks
```

---

# 17. `range()` Syntax to Remember

There are three common forms.

### One argument

```
range(stop)
```

Example:

```
range(5)
```

Result:

```
0 1 2 3 4
```

### Two arguments

```
range(start, stop)
```

Example:

```
range(2, 6)
```

Result:

```
2 3 4 5
```

### Three arguments

```
range(start, stop, step)
```

Example:

```
range(0, 10, 2)
```

Result:

```
0 2 4 6 8
```

---

# 18. One-Line Definition

> **`range()` generates a sequence of numbers that can be used to control iteration in a loop.**

### Remember these rules

```
range(5)
→ 0 1 2 3 4

range(1, 6)
→ 1 2 3 4 5

range(0, 10, 2)
→ 0 2 4 6 8

range(5, 0, -1)
→ 5 4 3 2 1
```

The **next point is `enumerate()`**.