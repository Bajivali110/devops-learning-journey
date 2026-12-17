# Python Modules for Platform Engineering — Detailed Notes

---

# 1. `platform` Module

## What is `platform`?

`platform` is a **Python Standard Library module** used to obtain information about the system and Python environment.

You don't need to install it.

```
import platform
```

It is mainly useful for answering:

> **"What kind of system am I running on?"**

For Platform Engineering, this is useful when your automation needs to understand the operating system, kernel, architecture, or Python runtime.

---

## Important `platform` functions

### `platform.system()`

Returns the operating system name.

```
import platform

print(platform.system())
```

Linux:

```
Linux
```

Windows:

```
Windows
```

macOS:

```
Darwin
```

### Real Platform Engineering use

You may need different commands depending on the OS:

```
if platform.system() == "Linux":
    print("Run Linux commands")

elif platform.system() == "Windows":
    print("Run Windows commands")
```

This is useful in **cross-platform automation**.

---

### `platform.release()`

Returns the system/kernel release.

```
print(platform.release())
```

Example:

```
6.17.0-35-generic
```

Useful when troubleshooting:

- Kernel compatibility
- OS upgrades
- Driver problems
- Application compatibility

---

### `platform.version()`

Returns more detailed system/kernel version information.

```
print(platform.version())
```

Example:

```
#35-Ubuntu SMP PREEMPT_DYNAMIC ...
```

---

### `platform.machine()`

Returns the machine architecture.

```
print(platform.machine())
```

Example:

```
x86_64
```

or:

```
aarch64
```

This matters in Platform Engineering because architecture affects:

- Docker images
- Kubernetes nodes
- binaries
- packages
- VM images
- ARM vs x86 systems

---

### `platform.processor()`

Returns processor information when available.

```
print(platform.processor())
```

Example:

```
Intel(R) Xeon(R) CPU ...
```

**Important:** Don't depend on this function for detailed CPU monitoring. It may return limited or even empty information on some Linux systems.

For actual CPU metrics, `psutil` is better.

---

### `platform.node()`

Returns the system's network node name.

```
print(platform.node())
```

Example:

```
BajiTesting
```

You can also use:

```
socket.gethostname()
```

for hostname-related work.

---

### `platform.architecture()`

Returns information about the architecture of the Python executable.

```
print(platform.architecture())
```

Example:

```
('64bit', 'ELF')
```

---

### `platform.platform()`

Returns a combined platform description.

```
print(platform.platform())
```

Example:

```
Linux-6.17.0-35-generic-x86_64-with-glibc2.39
```

Useful for quickly collecting general system information.

---

### `platform.uname()`

Returns several system details together.

```
info = platform.uname()

print(info)
```

You can access:

```
info.system
info.node
info.release
info.version
info.machine
info.processor
```

Example:

```
import platform

info = platform.uname()

print("OS:", info.system)
print("Hostname:", info.node)
print("Kernel:", info.release)
print("Version:", info.version)
print("Architecture:", info.machine)
print("Processor:", info.processor)
```

---

## Platform Engineering summary

```
platform
│
├── system()       → Operating system
├── release()      → Kernel release
├── version()      → Detailed version
├── machine()      → Architecture
├── processor()    → Processor information
├── node()         → Node/hostname
├── architecture() → 32/64-bit information
├── platform()     → Combined platform information
└── uname()        → Multiple system details
```

---

# 2. `socket` Module

## What is `socket`?

`socket` is a **Python Standard Library module** used for network communication and network-related information.

You don't install it.

```
import socket
```

Think:

> **`socket` → networking**

For Platform Engineering, it becomes useful when working with:

- Hostnames
- IP addresses
- DNS
- Ports
- Network connections
- TCP/UDP
- Service connectivity

---

## `socket.gethostname()`

Gets the hostname of the machine running the Python program.

```
import socket

hostname = socket.gethostname()

print("Hostname:", hostname)
```

Example:

```
Hostname: BajiTesting
```

This is one of the functions we already used in your System Information Tool.

---

## `socket.gethostbyname()`

Gets an IPv4 address from a hostname.

```
import socket

ip = socket.gethostbyname("example.com")

print("IP:", ip)
```

Example:

```
IP: 93.184.216.34
```

This is essentially a simple DNS lookup.

---

## `socket.gethostbyname_ex()`

Provides more detailed hostname/IP information.

```
result = socket.gethostbyname_ex("example.com")

print(result)
```

You may get:

```
(
    'example.com',
    [],
    ['93.184.216.34']
)
```

---

## `socket.getaddrinfo()`

This is more powerful and useful for real networking automation.

```
import socket

result = socket.getaddrinfo("example.com", 443)

print(result)
```

It can provide information such as:

- IPv4/IPv6
- TCP/UDP
- Address information
- Port information

For Platform Engineering, this is more useful when dealing with services that may support IPv4 and IPv6.

---

## `socket.getfqdn()`

Gets the fully qualified domain name.

```
print(socket.getfqdn())
```

Example:

```
server01.example.internal
```

Useful in server/infrastructure environments where machines have FQDNs.

---

## `socket.create_connection()`

Used to attempt a TCP connection to a host and port.

```
import socket

connection = socket.create_connection(("example.com", 443), timeout=5)

print("Connection successful")

connection.close()
```

This is useful for basic **connectivity checks**.

For example, your Platform Engineering automation could check:

```
Can server A connect to server B on port 5432?
```

or:

```
Can application server connect to database server?
```

---

## `socket` summary

```
socket
│
├── gethostname()       → Hostname
├── gethostbyname()     → IPv4 address
├── gethostbyname_ex()  → Hostname + aliases + addresses
├── getaddrinfo()       → Detailed address information
├── getfqdn()           → FQDN
└── create_connection() → Test TCP connectivity
```

---

# 3. `psutil` Module

## What is `psutil`?

`psutil` stands for **process and system utilities**.

Unlike `platform`, `psutil` is a **third-party Python library**, so you normally need to install it.

On your Ubuntu server you used:

```
apt install python3-psutil
```

Then:

```
import psutil
```

Think:

> **`psutil` → What is my server doing right now?**

This is extremely useful for Platform Engineering.

It can provide:

```
CPU
RAM
Disk
Network
Processes
System uptime
```

---

# CPU

### `psutil.cpu_percent()`

Gets CPU utilization.

```
import psutil

cpu = psutil.cpu_percent(interval=1)

print("CPU:", cpu, "%")
```

Example:

```
CPU: 23.5 %
```

---

### `psutil.cpu_count()`

Gets the number of CPUs/cores available to Python.

```
print(psutil.cpu_count())
```

Example:

```
8
```

You can also distinguish logical CPUs:

```
psutil.cpu_count(logical=True)
```

and physical CPUs:

```
psutil.cpu_count(logical=False)
```

---

### `psutil.cpu_freq()`

Gets CPU frequency information.

```
print(psutil.cpu_freq())
```

---

# RAM

### `psutil.virtual_memory()`

Gets memory information.

```
memory = psutil.virtual_memory()

print(memory)
```

It contains values such as:

```
total
available
percent
used
free
buffers
cached
```

Instead of printing the entire object:

```
print(memory)
```

extract individual fields:

```
print(memory.total)
print(memory.used)
print(memory.available)
print(memory.percent)
```

---

### Converting bytes to GB

`memory.total` is returned in bytes.

```
total = memory.total / (1024 ** 3)
```

Then:

```
print(f"RAM: {total:.2f} GB")
```

Remember:

```
.2f
```

means **2 digits after the decimal point**.

Example:

```
17.5643 → 17.56
```

---

# Disk

### `psutil.disk_usage()`

Gets disk usage for a path.

Linux:

```
import psutil

disk = psutil.disk_usage("/")

print(disk)
```

You can extract:

```
print("Total:", disk.total)
print("Used:", disk.used)
print("Free:", disk.free)
print("Usage:", disk.percent)
```

Example:

```
Total: 100 GB
Used: 65 GB
Free: 35 GB
Usage: 65%
```

This is much more useful for your System Information Tool than simply running `df` manually.

---

### `psutil.disk_partitions()`

Gets mounted disk/partition information.

```
partitions = psutil.disk_partitions()

for partition in partitions:
    print(partition)
```

Useful when you need to discover mounted filesystems.

---

# Network

### `psutil.net_if_addrs()`

Gets network interface addresses.

```
interfaces = psutil.net_if_addrs()

for interface, addresses in interfaces.items():
    print(interface)
    print(addresses)
```

This can help identify interfaces such as:

```
eth0
ens160
enp0s3
```

and their IP addresses.

---

### `psutil.net_if_stats()`

Gets network interface status.

```
stats = psutil.net_if_stats()

for interface, data in stats.items():
    print(interface, data)
```

Useful for checking whether an interface is up/down and other interface properties.

---

### `psutil.net_io_counters()`

Gets network traffic statistics.

```
network = psutil.net_io_counters()

print("Bytes Sent:", network.bytes_sent)
print("Bytes Received:", network.bytes_recv)
```

Useful for monitoring network traffic.

---

# Processes

### `psutil.process_iter()`

One of the most useful functions for server automation.

```
import psutil

for process in psutil.process_iter():
    print(process.pid, process.name())
```

You can discover running processes.

Example:

```
1234 nginx
1456 postgres
1789 python3
```

You can also get CPU/memory usage of processes.

---

### `psutil.Process()`

Access information about a specific process.

```
process = psutil.Process(1234)

print(process.name())
print(process.status())
print(process.cpu_percent())
print(process.memory_percent())
```

Useful for troubleshooting a particular process.

---

# System Uptime

### `psutil.boot_time()`

Returns the system boot time as a Unix timestamp.

```
print(psutil.boot_time())
```

You can use this to calculate how long the server has been running.

---

# `psutil` summary

```
psutil
│
├── CPU
│   ├── cpu_percent()
│   ├── cpu_count()
│   └── cpu_freq()
│
├── Memory
│   └── virtual_memory()
│
├── Disk
│   ├── disk_usage()
│   └── disk_partitions()
│
├── Network
│   ├── net_if_addrs()
│   ├── net_if_stats()
│   └── net_io_counters()
│
├── Processes
│   ├── process_iter()
│   └── Process()
│
└── System
    └── boot_time()
```

---

# 4. `time` Module

## What is `time`?

`time` is a **Python Standard Library module** for time-related operations.

```
import time
```

For Platform Engineering, one of its most common uses is **controlling the timing of scripts and monitoring loops**.

---

## `time.sleep()`

You already used this.

```
time.sleep(1)
```

Means:

> Pause execution for 1 second.

Example:

```
import time

print("Start")

time.sleep(5)

print("End")
```

The script waits 5 seconds between the two outputs.

---

## `time.time()`

Returns the current Unix timestamp.

```
timestamp = time.time()

print(timestamp)
```

Example:

```
1788600000.123
```

This is the number of seconds since the Unix epoch.

Useful for:

- Measuring duration
- Recording timestamps
- Comparing start/end times
- Automation scripts

Example:

```
import time

start = time.time()

# Some operation

end = time.time()

print("Execution time:", end - start)
```

---

## `time.ctime()`

Converts a timestamp into a readable time.

```
print(time.ctime())
```

Example:

```
Sat Sep  5 10:30:20 2026
```

---

## `time.localtime()`

Returns local time information as a structured object.

```
current = time.localtime()

print(current)
```

You can access:

```
current.tm_year
current.tm_mon
current.tm_mday
current.tm_hour
current.tm_min
current.tm_sec
```

---

## `time.gmtime()`

Returns UTC time.

```
print(time.gmtime())
```

Useful when you want to work consistently with UTC in infrastructure systems.

---

## `time.strftime()`

Formats time into a readable format.

```
import time

print(time.strftime("%Y-%m-%d %H:%M:%S"))
```

Example:

```
2026-09-05 10:30:20
```

This is very useful for **logs**.

For example:

```
timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

print(timestamp, "CPU check completed")
```

---

# `time` summary

```
time
│
├── sleep()    → Pause execution
├── time()     → Unix timestamp
├── ctime()    → Human-readable time
├── localtime()→ Local time structure
├── gmtime()   → UTC time structure
└── strftime() → Format time
```

---

# Final Comparison

This is the part I want you to remember for Platform Engineering:

|Module|Main question it answers|
|---|---|
|`platform`|**What system am I running on?**|
|`socket`|**What is the network identity/connectivity of this machine?**|
|`psutil`|**What is the machine doing right now?**|
|`time`|**When/how long/how frequently should something happen?**|

And their type:

```
platform → Standard Library
socket   → Standard Library
psutil   → Third-party library
time     → Standard Library
```

### Your System Information Tool now maps like this

```
System Information Tool
│
├── Hostname
│     └── socket
│
├── OS
│     └── platform
│
├── Kernel
│     └── platform
│
├── CPU
│     └── psutil
│
├── RAM
│     └── psutil
│
├── Disk
│     └── psutil
│
├── IP
│     └── socket / psutil
│
└── Uptime
      └── psutil / time
```

These four modules are a good foundation, but **they are not the complete Python toolkit for a Platform Engineer**. Once we finish this project, the next major modules worth learning are things like `os`, `subprocess`, `pathlib`, `json`, `logging`, `shutil`, `re`, and HTTP/API-related tooling.