## 1. Objective

In this practical, you created and executed a Python function that checks basic health information on your Ubuntu server.

Your script was:

```
python3 health.py
```

It ran successfully on your server, `BajiTesting`, and displayed CPU, memory, and disk usage.

### Learning outcomes

After this practical, you should understand:

- How to define and call a Python function.
    
- How to use a function to group related operations.
    
- How to collect server information using Python modules.
    
- How to use variables, conditions, and formatted output inside a function.
    
- How to interpret the health report.
    
- How to run the script on a Linux server and compare its results with Linux commands.
    

## 2. What is a Python function?

A function is a reusable block of code that performs a specific task.

Instead of writing the same code repeatedly, you can place it inside a function and call that function whenever required.

For example, a server health check involves several operations:

1. Get the server hostname.
    
2. Check CPU usage.
    
3. Check memory usage.
    
4. Check disk usage.
    
5. Display the results.
    
6. Check whether any usage value is above a threshold.
    

We can group these operations into one function called `check_server_health()`.

### Basic syntax

```
def function_name():
    # Code inside the function
    statement
```

- `def` is the Python keyword used to define a function.
    
- `function_name` is the name you choose for the function.
    
- Parentheses `()` are used after the function name.
    
- The colon `:` starts the function body.
    
- Indentation identifies the statements that belong to the function.
    

Example:

```
def greet():
    print("Hello")
```

This defines the function, but it does not execute it yet.

To execute the function, call it:

```
greet()
```

Output:

```
Hello
```

Important: Defining a function and calling a function are two different actions.

## 3. Your server health check script

This is the script you executed on `BajiTesting`:

```
import socket
import psutil

def check_server_health():
    hostname = socket.gethostname()
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage("/").percent

    print("Server Health Report")
    print("--------------------")
    print("Hostname:", hostname)
    print("CPU Usage:", cpu_usage, "%")
    print("Memory Usage:", memory_usage, "%")
    print("Disk Usage:", disk_usage, "%")

    if cpu_usage > 80:
        print("WARNING: High CPU usage")
    else:
        print("CPU status: Normal")

    if memory_usage > 80:
        print("WARNING: High memory usage")
    else:
        print("Memory status: Normal")

    if disk_usage > 80:
        print("WARNING: High disk usage")
    else:
        print("Disk status: Normal")

check_server_health()
```

## 4. Detailed explanation of the code

### 4.1 Importing modules

```
import socket
import psutil
```

A module is a Python file or library that provides reusable functionality.

#### `socket`

The `socket` module provides networking-related functionality. In this script, it is used to get the system hostname.

```
hostname = socket.gethostname()
```

#### `psutil`

`psutil` is a third-party Python library used to retrieve system and process information.

This script uses it to check:

- CPU usage
    
- Memory usage
    
- Disk usage
    

If `psutil` is not installed in your Python environment, install it with:

```
python3 -m pip install psutil
```

If you are using a virtual environment, activate it before installing the package.

### 4.2 Defining the function

```
def check_server_health():
```

This line defines a function named `check_server_health`.

The function name describes its purpose: checking the server's health information.

The parentheses are empty because this version of the function does not receive any parameters.

The colon `:` starts the function body. Every statement inside the function must be indented consistently.

```
def check_server_health():
    hostname = socket.gethostname()
    cpu_usage = psutil.cpu_percent(interval=1)
```

Both statements are part of the function because they are indented.

### 4.3 Getting the hostname

```
hostname = socket.gethostname()
```

This retrieves the hostname of the machine where the script is running.

Your output showed:

```
Hostname: BajiTesting
```

That confirms the script was executed on your Ubuntu VM named `BajiTesting`.

Important: This function checks the machine where Python runs. If you execute it on your laptop, it checks your laptop. It does not automatically connect to a remote server.

### 4.4 Checking CPU usage

```
cpu_usage = psutil.cpu_percent(interval=1)
```

This retrieves CPU utilization as a percentage.

The argument:

```
interval=1
```

tells `psutil` to measure CPU activity over a one-second interval before returning the result.

Your output:

```
CPU Usage: 1.7 %
```

This means the CPU utilization measured by the script was approximately 1.7% during its sampling interval.

CPU usage can change from moment to moment. A low reading does not prove that the server never experiences high CPU usage; it represents the measurement taken when the script ran.

### 4.5 Checking memory usage

```
memory_usage = psutil.virtual_memory().percent
```

This retrieves the percentage of memory usage reported by `psutil`.

Your output:

```
Memory Usage: 23.4 %
```

This means the reported memory utilization was 23.4% when the script ran.

Memory usage can change as applications start, stop, or allocate memory.

### 4.6 Checking disk usage

```
disk_usage = psutil.disk_usage("/").percent
```

This retrieves the disk usage percentage for the filesystem mounted at `/`.

Your output:

```
Disk Usage: 58.5 %
```

This means the root filesystem was reported as 58.5% used.

Important: The script checks `/` only. It does not automatically check every mounted filesystem, such as `/var`, `/home`, or a separate data disk.

To inspect mounted filesystems from Linux, use:

```
df -h
```

To inspect only the root filesystem:

```
df -h /
```

## 5. Displaying the health report

```
print("Server Health Report")
print("--------------------")
print("Hostname:", hostname)
print("CPU Usage:", cpu_usage, "%")
print("Memory Usage:", memory_usage, "%")
print("Disk Usage:", disk_usage, "%")
```

The `print()` function displays information in the terminal.

For example:

```
print("Hostname:", hostname)
```

If `hostname` contains `"BajiTesting"`, the output becomes:

```
Hostname: BajiTesting
```

The script displays the collected values before checking whether they exceed the warning threshold.

## 6. Using conditions to evaluate server health

The script uses `if` and `else` statements.

### CPU check

```
if cpu_usage > 80:
    print("WARNING: High CPU usage")
else:
    print("CPU status: Normal")
```

The condition checks whether CPU usage is greater than 80%.

- If CPU usage is above 80%, it prints a warning.
    
- Otherwise, it prints `CPU status: Normal`.
    

Your CPU usage was 1.7%, so the condition was false and the `else` block executed.

### Memory check

```
if memory_usage > 80:
    print("WARNING: High memory usage")
else:
    print("Memory status: Normal")
```

Your memory usage was 23.4%, so it printed:

```
Memory status: Normal
```

### Disk check

```
if disk_usage > 80:
    print("WARNING: High disk usage")
else:
    print("Disk status: Normal")
```

Your root filesystem usage was 58.5%, so it printed:

```
Disk status: Normal
```

### Understanding the threshold

The value `80` is a threshold selected in the script. It is not a universal definition of a healthy server.

In this example:

|Usage value|Script result|
|---|---|
|20%|Normal|
|65%|Normal|
|80%|Normal|
|81%|Warning|
|95%|Warning|

Because the condition uses `> 80`, a value of exactly 80% does not trigger the warning. If you wanted a warning at 80% or higher, the condition would be:

```
if cpu_usage >= 80:
```

In production, thresholds should be chosen based on the server's workload and monitoring requirements.

## 7. Calling the function

At the end of your script:

```
check_server_health()
```

This is the function call.

When Python reaches this line, it executes the statements inside `check_server_health()`.

The function call is important. Without it, Python would define the function but would not run its health-check statements.

### Execution flow

Start: Python runs `health.py`

Import `socket` and `psutil`

Define `check_server_health()`

Call `check_server_health()`

Collect hostname, CPU, memory, and disk usage

Print values and evaluate thresholds

End: Health report is displayed

## 8. Understanding your actual output

You received:

```
Server Health Report
--------------------
Hostname: BajiTesting
CPU Usage: 1.7 %
Memory Usage: 23.4 %
Disk Usage: 58.5 %
CPU status: Normal
Memory status: Normal
Disk status: Normal
```

### Interpretation

- Hostname: The script ran on `BajiTesting`.
    
- CPU: The measured CPU usage was low at that moment.
    
- Memory: The reported memory usage was 23.4%.
    
- Disk: The root filesystem was 58.5% used.
    
- Status: Each measured value was below the script's 80% warning threshold.
    

The report shows that the script worked as expected. It is a basic health snapshot, not a complete production monitoring system.

## 9. Running the script on Ubuntu

You ran the script from:

```
root@BajiTesting:~/test-results#
```

Your command was:

```
python3 health.py
```

Useful commands:

```
# Confirm Python version
python3 --version

# Check the current directory
pwd

# List files
ls -l

# Display the script
cat health.py

# Execute the script
python3 health.py
```

For this script, root privileges are normally unnecessary. You can run it as a regular user if that user has Python and the required `psutil` package installed.

## 10. Compare with Linux monitoring commands

You can compare the Python report with standard Linux commands.

### CPU

```
top
```

Displays live process and CPU information.

### Memory

```
free -h
```

Displays memory and swap information in a human-readable format.

### Disk

```
df -h /
```

Displays usage for the root filesystem.

The results may not exactly match your Python output because the commands may measure usage at different times or present the information differently.

## 11. Limitations of this script

This script is useful for learning and basic checks, but it has limitations:

1. It checks only the local machine where the script runs.
    
2. It checks disk usage for `/` only.
    
3. It takes one CPU measurement over a one-second interval.
    
4. It prints the report to the terminal; it does not save the report to a file.
    
5. It does not send email, SMS, or monitoring alerts.
    
6. The 80% threshold is hard-coded.
    
7. It does not repeatedly monitor the server.
    

For production monitoring, you would typically add logging, configurable thresholds, checks for selected mounted filesystems, repeated measurements, and alerting.

## 12. Key points to remember

- A function groups related code into one reusable unit.
    
- `def` defines a function.
    
- Calling the function executes its body.
    
- Indentation determines which statements belong to the function.
    
- `socket.gethostname()` retrieves the hostname.
    
- `psutil.cpu_percent()` measures CPU utilization.
    
- `psutil.virtual_memory().percent` reports memory utilization.
    
- `psutil.disk_usage("/").percent` reports usage for the root filesystem.
    
- `if` and `else` evaluate the measurements against thresholds.
    
- This script checks the local machine, not a remote server.
    

## 13. Practice task

Make a copy of `health.py` and change the warning threshold from 80% to 70%.

Update the CPU, memory, and disk conditions:

```
if cpu_usage > 70:
```

Run the script again:

```
python3 health.py
```

Observe whether the status messages change. This will help you understand how the function uses conditions to evaluate the collected server metrics.