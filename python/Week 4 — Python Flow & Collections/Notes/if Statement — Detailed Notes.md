
## 1. What is `if`?

`if` is used to make a **decision** in a Python program.

The basic idea is:

```
IF something is true
    → do something
```

For example:

```
cpu = 85

if cpu > 80:
    print("CPU is high")
```

Python checks:

```
Is 85 > 80?
     ↓
    Yes
     ↓
Print "CPU is high"
```

---

# 2. Basic Syntax

```
if condition:
    statement
```

Example:

```
age = 25

if age >= 18:
    print("Adult")
```

There are three important things here:

```
if age >= 18:
    print("Adult")
```

### `if`

Python keyword that starts the condition.

### `age >= 18`

The **condition**.

### `:`

The colon tells Python:

> The code belonging to this `if` starts here.

### Indentation

```
if age >= 18:
    print("Adult")
```

The `print()` must be indented.

Normally we use **4 spaces**.

---

# 3. How the condition works

The condition produces either:

```
True
```

or:

```
False
```

Example:

```
cpu = 85

print(cpu > 80)
```

Output:

```
True
```

Therefore:

```
if cpu > 80:
    print("High CPU")
```

will execute.

But:

```
cpu = 50

if cpu > 80:
    print("High CPU")
```

The condition is:

```
50 > 80
False
```

So nothing is printed.

---

# 4. Comparison Operators with `if`

You will commonly use these:

|Operator|Meaning|
|---|---|
|`==`|Equal to|
|`!=`|Not equal to|
|`>`|Greater than|
|`<`|Less than|
|`>=`|Greater than or equal|
|`<=`|Less than or equal|

Example:

```
cpu = 85

if cpu > 80:
    print("High CPU")
```

Another:

```
memory = 90

if memory >= 90:
    print("Critical memory usage")
```

Another:

```
os_name = "Linux"

if os_name == "Linux":
    print("Linux server")
```

---

# 5. `if` with Strings

You can compare strings.

```
os_name = "Linux"

if os_name == "Linux":
    print("This is a Linux server")
```

The comparison is:

```
"Linux" == "Linux"
       ↓
      True
```

Therefore the `print()` executes.

---

# 6. `if` with Numbers

Example:

```
disk_usage = 75

if disk_usage > 70:
    print("Disk usage is high")
```

Here:

```
75 > 70
 ↓
True
```

Output:

```
Disk usage is high
```

---

# 7. Real Platform Engineering Example

This is where `if` becomes useful.

You already created a server monitoring script using `psutil`.

Suppose:

```
import psutil

cpu = psutil.cpu_percent(interval=1)

if cpu > 80:
    print("WARNING: High CPU usage")
```

Now your script isn't merely **collecting information**.

It is **making a decision based on the information**.

That's an important step in automation.

---

# 8. RAM Example

```
import psutil

memory = psutil.virtual_memory()

if memory.percent > 80:
    print("WARNING: High RAM usage")
```

If RAM is:

```
65%
```

then:

```
65 > 80
False
```

Nothing happens.

If RAM is:

```
90%
```

then:

```
90 > 80
True
```

Output:

```
WARNING: High RAM usage
```

---

# 9. Disk Example

```
import psutil

disk = psutil.disk_usage("/")

if disk.percent > 80:
    print("WARNING: Disk usage is high")
```

If:

```
Disk usage = 52.3%
```

then:

```
52.3 > 80
False
```

No warning.

If:

```
Disk usage = 91%
```

then:

```
91 > 80
True
```

Output:

```
WARNING: Disk usage is high
```

---

# 10. `if` Does Not Mean "Print"

This is important.

You might initially see:

```
if cpu > 80:
    print("High CPU")
```

and think `if` is related to printing.

It isn't.

`if` controls **whether code should execute**.

For example:

```
cpu = 85

if cpu > 80:
    cpu_status = "WARNING"
```

There is no `print()` at all.

The `if` still works.

Afterward:

```
print(cpu_status)
```

---

# 11. Multiple Statements Inside `if`

You can have several statements.

```
cpu = 90

if cpu > 80:
    print("CPU is high")
    print("Investigate running processes")
    print("Check application health")
```

All three statements execute when the condition is `True`.

---

# 12. Indentation Is Important

Correct:

```
if cpu > 80:
    print("High CPU")
```

Incorrect:

```
if cpu > 80:
print("High CPU")
```

Python will raise an indentation error.

Also be careful with inconsistent indentation:

```
if cpu > 80:
    print("High CPU")
      print("Check server")
```

That is also incorrect.

Use **4 spaces** consistently.

---

# 13. `if` Can Be Used Inside a Loop

This is extremely important for monitoring scripts.

```
import psutil
import time

for i in range(5):

    cpu = psutil.cpu_percent(interval=1)

    if cpu > 80:
        print("WARNING: High CPU")

    print("CPU:", cpu, "%")
```

The flow is:

```
Start loop
   ↓
Get CPU
   ↓
Is CPU > 80?
   ↓
Yes → WARNING
   ↓
Print CPU
   ↓
Next iteration
```

This is a basic form of **continuous decision-making**.

---

# 14. `if` with `break`

Later, you will learn `break`.

For example:

```
while True:
    cpu = psutil.cpu_percent(interval=1)

    if cpu > 90:
        print("Critical CPU")
        break
```

Here `if` makes the decision, while `break` stops the loop.

Don't worry about `break` yet—we'll study it separately.

---

# 15. `if` with Boolean Values

Python has two Boolean values:

```
True
False
```

Example:

```
server_healthy = True

if server_healthy:
    print("Server is healthy")
```

Because:

```
server_healthy = True
```

the code runs.

If:

```
server_healthy = False
```

it doesn't run.

---

# 16. `if` with a Function Result

This is very important for Platform Engineering.

You don't have to manually provide the value.

Example:

```
import psutil

if psutil.cpu_percent(interval=1) > 80:
    print("High CPU usage")
```

Here Python:

```
Run psutil.cpu_percent()
        ↓
Get CPU value
        ↓
Compare with 80
        ↓
True/False
        ↓
Execute if required
```

This pattern appears frequently in automation.

---

# 17. `if` in Your System Information Project

Eventually your project can evolve from:

```
cpu = psutil.cpu_percent(interval=1)

print("CPU:", cpu)
```

to:

```
cpu = psutil.cpu_percent(interval=1)

print("CPU:", cpu, "%")

if cpu > 80:
    print("WARNING: High CPU usage")
```

Similarly:

```
memory = psutil.virtual_memory()

print("RAM:", memory.percent, "%")

if memory.percent > 80:
    print("WARNING: High RAM usage")
```

And:

```
disk = psutil.disk_usage("/")

print("Disk:", disk.percent, "%")

if disk.percent > 80:
    print("WARNING: High Disk usage")
```

This is the direction we're going with the project.

---

# 18. Important Difference: `=` vs `==`

This causes a lot of beginner mistakes.

### `=`

Assignment:

```
cpu = 80
```

Means:

> Put 80 into `cpu`.

### `==`

Comparison:

```
cpu == 80
```

Means:

> Is `cpu` equal to 80?

Example:

```
cpu = 80

if cpu == 80:
    print("CPU is exactly 80%")
```

Correct.

Don't write:

```
if cpu = 80:
```

That's invalid Python.

---

# 19. `if` Conditions Can Be Calculations

Example:

```
total = 100
used = 90

if used / total * 100 > 80:
    print("High usage")
```

Python calculates the expression first.

```
90 / 100 × 100
       ↓
      90
       ↓
90 > 80
       ↓
True
```

Then it executes the code.

---

# 20. Practical Practice

Create:

```
week4_if.py
```

Start with this:

```
cpu = 85

if cpu > 80:
    print("WARNING: High CPU usage")
```

Then test these values one at a time:

```
50
75
80
81
95
```

Observe when the warning appears.

### Then try this:

```
memory = 75

if memory > 80:
    print("WARNING: High RAM usage")
```

Test:

```
50
80
81
95
```

---

# The Core Concept You Need to Remember

Don't memorize the syntax blindly.

Think:

```
                 condition
                    ↓
              Is it TRUE?
               /       \
             YES        NO
              ↓          ↓
        execute code   skip code
```

Python:

```
if condition:
    code_to_execute
```

For Platform Engineering:

```
Metric
  ↓
Condition
  ↓
Decision
  ↓
Action
```

Example:

```
CPU = 92%
   ↓
CPU > 80?
   ↓
YES
   ↓
Generate warning
```

**This is the first step from writing Python programs to writing automation logic.**