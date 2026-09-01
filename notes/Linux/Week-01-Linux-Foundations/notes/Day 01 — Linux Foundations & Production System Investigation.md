## Week

**Week 01 — Linux Foundations**

# 🎯 Day 1 Objective

Today is not about memorizing Linux commands.

The goal is to develop the **first-level Linux troubleshooting mindset** required when working with an unfamiliar production server.

By the end of Day 1, I should be able to:

- Explain what Linux and the Linux kernel are.
- Explain Linux distributions.
- Understand the basic Linux architecture.
- Understand user space and kernel space.
- Understand the relationship between terminal, shell, commands and the kernel.
- Approach an unfamiliar Linux server systematically.
- Identify the operating system and kernel.
- Identify CPU, memory, disk and inode information.
- Identify processes consuming CPU or memory.
- Read important fields from `ps` output.
- Investigate filesystem usage using `df` and `du`.
- Understand why `df` and `du` can show different results.
- Understand the difference between observation and diagnosis.
- Perform basic production-safe investigation without blindly changing anything.

# 1. The Linux Mindset

Before learning commands, understand this:

> **A Linux Platform Engineer does not start by running random commands.**

When something happens on a production server, the basic workflow is:

```
Problem / Alert
      ↓
Understand the situation
      ↓
Collect evidence
      ↓
Interpret the evidence
      ↓
Identify the affected resource
      ↓
Investigate the cause
      ↓
Choose the safest action
      ↓
Make the change
      ↓
Verify recovery
      ↓
Document what happened
```

### Example

Suppose monitoring says:

```
CPU utilization: 95%
```

A beginner may think:

> "CPU is high. I should restart something."

A production engineer thinks:

> "Which process is consuming CPU? Is the usage sustained? Is this expected? What changed? What evidence do I need before taking action?"

That difference is extremely important.

# 2. Linux Is More Than Commands

You will use commands such as:

```
ps
top
free
df
du
uname
ls
```

But knowing the syntax isn't enough.

For every command, learn:

```
What does it do?
      ↓
Why would I use it?
      ↓
What does its output mean?
      ↓
When would I use it in production?
      ↓
What should I investigate next?
      ↓
What should I NOT do blindly?
```

This is the learning method we will follow throughout the roadmap.

---

# 3. What Is Linux?

Linux is an open-source operating-system **kernel**.

The kernel is the core component responsible for managing system resources and providing services to applications.

The kernel handles areas such as:

- Process management
- CPU scheduling
- Memory management
- Filesystems
- Networking
- Devices
- Security
- Hardware interaction

### Important distinction

```
Linux
   ↓
Kernel

Ubuntu
   ↓
Linux distribution
   ↓
Contains the Linux kernel + other software
```

Linux and Ubuntu are therefore **not the same thing**.

# 4. Linux Distribution

A Linux distribution combines the Linux kernel with the software required to provide a usable operating system.

Examples:

- Ubuntu
- Debian
- Red Hat Enterprise Linux
- Rocky Linux
- AlmaLinux
- Fedora
- SUSE Linux Enterprise
- Arch Linux

Different distributions can differ in:

- Package management
- Default configuration
- Service management
- Filesystem conventions
- Administration tools
- Release lifecycle

### Production relevance

When you receive an unfamiliar server, one of the first things you should determine is:

> **What operating system and distribution am I working with?**

Don't assume it's Ubuntu just because your lab is Ubuntu.

# 5. Linux Architecture

A simplified architecture:

+---------------------------------------+
|            Applications               |
|                                       |
| Web Server | Database | Python | Git  |
| Docker | Kubernetes | Other Software  |
+---------------------------------------+
|              User Space               |
+---------------------------------------+
|           System Libraries            |
+---------------------------------------+
|             System Calls              |
+---------------------------------------+
|                Kernel                 |
|                                       |
| Process Management                    |
| Memory Management                     |
| Filesystem                            |
| Networking                            |
| Device Management                     |
| Security                              |
+---------------------------------------+
|               Hardware                |
+---------------------------------------+


The basic relationship is:

```
Application
     |
     ↓
System Call
     |
     ↓
Linux Kernel
     |
     ↓
Hardware / System Resource
```

Applications normally don't directly control protected hardware resources.

The kernel provides the controlled interface.

# 6. User Space vs Kernel Space

## User Space

Normal applications operate in user space.

Examples:
Shell
Python
Git
Web servers
Databases
Monitoring agents
Container processes
## Kernel Space

The Linux kernel operates in kernel space.

It manages:
CPU
Memory
Processes
Filesystems
Networking
Devices
Security
**Mental model**

+----------------------+
|      User Space      |
| Applications         |
+----------+-----------+
           |
      System Calls
           |
+----------v-----------+
|     Kernel Space     |
| CPU / Memory / Disk  |
| Network / Devices    |
+----------+-----------+
           |
+----------v-----------+
|       Hardware       |
+----------------------+

### Why this matters

If an application behaves badly, the kernel still needs to protect the rest of the system.

This separation is one of the foundations of Linux stability and security.

# 7. Terminal vs Shell

These are not the same thing.

## Terminal

The terminal provides an interface through which you interact with a shell.

Examples:

- SSH session
- GNOME Terminal
- Windows Terminal

## Shell

The shell interprets commands.

Common shells include:

bash
zsh
sh
fish

**Basic relationship:**

Terminal
    ↓
Shell
    ↓
Command
    ↓
Program
    ↓
Kernel

# 8. What Happens When I Run a Command?

Suppose you run:

Suppose you run:

```
ls
```

A simplified view is:

```
User
 ↓
Terminal
 ↓
Shell
 ↓
ls program
 ↓
System Calls
 ↓
Linux Kernel
 ↓
Filesystem
```

The actual implementation is more complicated, but this mental model is sufficient for Day 1.

# 9. Production Scenario — You Receive an Unknown Linux Server

Imagine you join a new company.

You are given SSH access:

```
server.example.internal
```

You have no idea:

- Which Linux distribution it uses
- Which kernel it runs
- How much CPU it has
- How much memory it has
- Which filesystems exist
- How much disk space is available
- Which processes are running
- Which applications are consuming resources

Your first job is **not to change anything**.

Your first job is:

> **Build an understanding of the server.**


# 10. Step 1 — Identify the Operating System

Run:

```
cat /etc/os-release
```

Important fields include:

```
NAME
VERSION
VERSION_ID
ID
```

Example:

```
NAME="Ubuntu"
VERSION_ID="24.04"
ID=ubuntu
```

### Why do we care?

Because the administration approach may differ between distributions.

For example, package management may differ:

```
Debian / Ubuntu → apt
RHEL / Rocky → dnf
SUSE → zypper
```

Do not assume the distribution.

**Discover it.**

---

# 11. Step 2 — Identify the Kernel

```
uname -r
```

This shows the kernel release.

For broader information:

```
uname -a
```

### Production use

Kernel information becomes important when investigating:

- Kernel-related problems
- Hardware compatibility
- Security vulnerabilities
- Driver issues
- Container/runtime problems
- Performance issues

But don't interpret a kernel version as "good" or "bad" without understanding the environment and requirements.

---

# 12. Step 3 — Identify the Host

```
hostname
```

More detailed information:

```
hostnamectl
```

When operating multiple servers, knowing which machine you are connected to is critical.

### Production mistake

One of the worst operational mistakes is executing a command on the **wrong server**.

Before making changes, verify:

```
hostname
```

and, when appropriate, verify other identity information.

# 13. Step 4 — Understand CPU Resources

Start with:

```
lscpu
```

Useful information includes:

- Architecture
- CPU model
- CPU count
- Cores
- Threads

You can also check:

```
nproc
```

`nproc` reports the number of processing units available to the current process environment.

### Important

CPU capacity is not the same as CPU utilization.

These commands answer different questions:

```
lscpu
    ↓
What CPU resources does this system have?

top / ps
    ↓
How are those resources being used?
```

---

# 14. Production Scenario — High CPU

Suppose monitoring reports:

```
CPU utilization > 90%
```

Do not immediately restart or kill a process.

First gather evidence.

### Check overall system activity

```
uptime
```

Then:

```
top
```

And identify CPU-heavy processes:

```
ps aux --sort=-%cpu | head -20
```


# 15. Understanding `ps aux`

```
ps aux
```

shows processes running on the system.

The options are commonly interpreted as:

```
a → processes associated with terminals of all users
u → user-oriented format
x → include processes without a controlling terminal
```

The output contains fields such as:

```
USER
PID
%CPU
%MEM
VSZ
RSS
TTY
STAT
START
TIME
COMMAND
```

Don't just memorize the names.

You need to understand what they tell you.

---

# 16. Reading Process Output

## USER

The account that owns the process.

Example:

```
root
postgres
www-data
```

This can help identify which service or application owns the process.

---

## PID

Process ID.

Example:

```
PID
4521
```

The PID is important because it lets you investigate a specific process.

For example:

```
ps -fp 4521
```

---

## `%CPU`

Approximate CPU utilization attributed to the process.

Important:

> A process can show more than 100% CPU on a multi-core system.

For example:

```
185% CPU
```

can indicate the process is using approximately 1.85 CPU cores.

Don't automatically treat a value above 100% as an error.

---

## `%MEM`

Percentage of physical memory associated with the process.

This should always be interpreted together with the system's total memory and current memory pressure.

A process using 10% of memory on a 256 GB server is very different from 10% on an 8 GB server.

---

## VSZ

Virtual memory size.

Do **not** interpret VSZ as:

> "This process is using this much physical RAM."

Virtual memory can include mappings and address space that aren't currently resident in physical memory.

---

## RSS

Resident Set Size.

This is a more useful indicator of the physical memory currently resident for the process.

Still, it isn't a perfect representation of an application's complete memory footprint because memory can be shared.

---

## TTY

The terminal associated with the process.

A service running in the background will often show:

```
?
```

---

## STAT

Process state.

Common states include:

```
R → Running
S → Interruptible sleep
D → Uninterruptible sleep
Z → Zombie
T → Stopped
```

A `D` or `Z` state may require further investigation depending on the situation.

---

## START

When the process started.

Useful when investigating:

- Recent restarts
- Deployment changes
- Unexpected process creation

---

## TIME

Accumulated CPU time consumed by the process.

It is **not** the same thing as how long the process has been running.

---

## COMMAND

The command used to start the process.

This is often one of the most useful fields because it helps identify what application or service the process belongs to.

# 17. Finding CPU-Heavy Processes

```
ps aux --sort=-%cpu | head -20
```

Read this as:

```
ps
 ↓
show processes
 ↓
sort by CPU
 ↓
highest CPU first
 ↓
show first 20 lines
```

### Production use

Use it when:

> "The server appears to have high CPU usage. Which processes are responsible?"

This command **does not diagnose the problem**.

It gives you evidence.

You then investigate the relevant PID.

```
ps -fp <PID>
```

Potential next steps depend on what that process actually is.

---

# 18. Finding Memory-Heavy Processes

```
ps aux --sort=-%mem | head -20
```

This answers:

> Which processes currently have the highest memory percentage?

Again:

**This is evidence, not a diagnosis.**

You must compare it with overall system memory.

---

# 19. Production Scenario — Memory Pressure

Suppose monitoring reports:

```
Memory utilization: 92%
```

First:

```
free -h
```

Important fields include:

```
total
used
free
shared
buff/cache
available
```

### The important field

For practical Linux troubleshooting, `available` is generally more useful than looking only at `free`.

Linux uses otherwise-unused memory for caching.

Therefore:

> High `used` memory does not automatically mean the server is in trouble.

You need to determine whether the system is actually under memory pressure.

# 20. Swap

Check:

```
free -h
```

and look at the swap line.

Also:

```
swapon --show
```

Swap is disk-backed space used as an extension of memory.

Heavy or unexpected swap activity can be a sign of memory pressure, but **swap existing on a server is not automatically a problem**.

Never conclude:

> "Swap is enabled, therefore the server has a memory problem."

Investigate the actual workload and pressure.

---

# 21. Production Scenario — Filesystem Almost Full

Suppose monitoring reports:

```
Filesystem usage: 93%
```

First:

```
df -hT
```

This tells you:

- Filesystem
- Filesystem type
- Total size
- Used space
- Available space
- Usage percentage
- Mount point

---

# 22. Check Inodes Too

A filesystem can have available disk space but still fail because it has exhausted its available inodes.

Check:

```
df -ih
```

This gives inode usage.

Therefore:

```
df -hT
    ↓
Is disk capacity exhausted?

df -ih
    ↓
Are inodes exhausted?
```

These are different problems.

---

# 23. `df` vs `du`

This distinction is essential.

### `df`

Answers:

> How much space is being used on the filesystem?

```
df -hT
```

### `du`

Answers approximately:

> Which files/directories are consuming space?

```
du -h --max-depth=1
```

These commands answer different questions.

---

# 24. Finding Large Directories

Basic:

```
du -h --max-depth=1
```

Sort largest first:

```
du -h --max-depth=1 | sort -hr
```

This is a very useful production investigation command.

Example:

```
15G     ./data
8.2G    ./logs
3.1G    ./backup
1.4G    ./cache
```

Now you know where to investigate further.

---

# 25. Drill Down

Suppose `/var` is large.

Run:

```
sudo du -xhd1 /var 2>/dev/null | sort -hr
```

Then if `/var/log` is large:

```
sudo du -xhd1 /var/log 2>/dev/null | sort -hr
```

The pattern is:

```
Filesystem
     ↓
Large directory
     ↓
Large subdirectory
     ↓
Large files
     ↓
Determine why they are growing
```

### Why `-x`?

`-x` tells `du` to stay on the same filesystem.

This is useful when investigating a particular filesystem because you don't want your directory calculation to wander into other mounted filesystems.


# 26. Find Large Individual Files

When you need to identify large files:

```
find /path -xdev -type f -size +500M -ls
```

This searches for files larger than 500 MB.

You can adjust the threshold:

```
-size +1G
-size +100M
-size +10G
```

### Production caution

Finding a large file does **not** mean you should delete it.

First determine:

- What created it?
- Is it still being used?
- Is it a database file?
- Is it a log?
- Is it a backup?
- Is it required by the application?
- Is there a retention policy?
- Is log rotation working?

---

# 27. `df` Full but `du` Doesn't Explain It

This is an important real-world situation.

You may see:

```
df -h
→ filesystem is 95% full
```

but:

```
du
→ doesn't account for all the space
```

One possible cause is a deleted file that is still held open by a running process.

Investigate with:

```
sudo lsof +L1
```

The file has been removed from the directory structure, but the process still has the file open.

The disk space may not be released until that process closes the file.

### Important lesson

Never assume:

> "`du` explains all filesystem usage."

It doesn't always.

---

# 28. Production Investigation Workflow

Now combine what we learned.

## CPU Problem

```
CPU alert
   ↓
uptime
   ↓
top
   ↓
ps aux --sort=-%cpu | head -20
   ↓
Identify PID
   ↓
ps -fp <PID>
   ↓
Identify application/service
   ↓
Investigate application-specific cause
   ↓
Take safe action
   ↓
Verify
```

---

## Memory Problem

```
Memory alert
   ↓
free -h
   ↓
Check available memory
   ↓
Check swap
   ↓
ps aux --sort=-%mem | head -20
   ↓
Identify suspicious process
   ↓
Investigate process/application
   ↓
Determine cause
   ↓
Take safe action
   ↓
Verify
```

---

## Disk Problem

```
Disk alert
   ↓
df -hT
   ↓
df -ih
   ↓
Identify affected filesystem
   ↓
du -h --max-depth=1 | sort -hr
   ↓
Drill down
   ↓
Find large files
   ↓
Determine why space is growing
   ↓
Take safe action
   ↓
Verify
```


# 29. The Most Important Production Rule

### Investigation ≠ remediation

Commands such as:

```
ps
top
df
du
free
```

are primarily **observation/investigation tools**.

Commands such as:

```
kill
rm
systemctl restart
```

can **change production state**.

Never jump from:

```
"I found something large/high"
```

directly to:

```
"I will delete/kill/restart it."
```

First understand the cause and impact.

---

# 30. What You Should Never Do Blindly

Avoid commands/actions like:

```
rm -rf
kill -9
systemctl restart
reboot
```

just because a metric looks abnormal.

Examples:

### Disk is full

Don't immediately:

```
rm -rf /var/log/*
```

### CPU is high

Don't immediately:

```
kill -9 <PID>
```

### Memory is high

Don't immediately restart random services.

The correct question is:

> **What evidence justifies the action?**

---

# 31. Hands-On Lab — Unknown Linux Server

This is your first proper investigation lab.

Imagine you have just received SSH access to an unknown Linux server.

You are allowed to **observe**, but not modify anything.

### Task 1 — Identify the server

Find:

```
Operating system
Distribution
Kernel
Hostname
Architecture
CPU count
Memory
Filesystem layout
```

Useful commands:

```
cat /etc/os-release
uname -r
hostname
uname -m
lscpu
free -h
df -hT
```

---

### Task 2 — CPU investigation

Answer:

> Which processes are currently consuming the most CPU?

Use:

```
ps aux --sort=-%cpu | head -20
```

For the top process, determine:

```
PID
USER
CPU %
COMMAND
START
```

Then investigate that PID:

```
ps -fp <PID>
```

---

### Task 3 — Memory investigation

Answer:

> Which processes are consuming the most memory?

```
ps aux --sort=-%mem | head -20
```

Then compare this with:

```
free -h
```

Do not just report the top process.

Explain whether the system appears to be under memory pressure based on the evidence available.

---

### Task 4 — Disk investigation

Check:

```
df -hT
df -ih
```

If a filesystem is significantly used, investigate its directories:

```
du -h --max-depth=1 /path | sort -hr
```

Do not delete anything.

---

# 32. Day 1 Mini Project

## Linux Server Diagnostic Report

Create:

```
mini-project/
└── linux-server-diagnostic/
```

The objective is to create a small diagnostic tool that collects information about a Linux server.

The first version should collect:

```
Server identity
----------------
Hostname
Operating System
Kernel
Architecture

CPU
----------------
CPU count
CPU information

Memory
----------------
Total
Available
Swap

Disk
----------------
Filesystem
Size
Used
Available
Usage %

System
----------------
Uptime

Processes
----------------
Top CPU processes
Top memory processes
```

### Important

Don't make the script simply dump commands.

The goal is eventually to turn raw system information into a **useful diagnostic report**.

For example:

```
========================================
       LINUX SERVER DIAGNOSTIC
========================================

SYSTEM
----------------------------------------
Hostname       :
OS             :
Kernel         :
Architecture   :

CPU
----------------------------------------
CPU Count      :
Top CPU Process:

MEMORY
----------------------------------------
Total          :
Available      :
Swap Used      :

DISK
----------------------------------------
Filesystem     :
Usage          :

PROCESS SUMMARY
----------------------------------------
Top CPU:
Top Memory:

========================================
```

We'll improve this project later as your Linux knowledge grows.

---

# 33. Daily Challenge

Do **not** use the notes for this challenge.

### Scenario

You receive this alert:

```
ALERT

Filesystem usage on /data:
92%
```

You have SSH access.

You don't know:

- What application uses `/data`
- Which directory is consuming space
- Whether the problem is files or inodes
- Whether anything can safely be deleted

### Your task

Write down the **investigation sequence** you would follow.

Don't worry about getting every command correct.

The important thing is your reasoning.

# 34. Interview Questions

Don't memorize the answers.

Explain them in your own words.

### Linux fundamentals

1. What is Linux?
2. What is the Linux kernel?
3. What is a Linux distribution?
4. What is the difference between Linux and Ubuntu?
5. What is user space?
6. What is kernel space?
7. What is a shell?
8. What is the difference between a terminal and a shell?
9. What is a system call?

### Production troubleshooting

10. A Linux server has 95% CPU usage. What would you check first?
11. How would you find the processes consuming the most CPU?
12. Why can a process show more than 100% CPU?
13. How would you investigate high memory usage?
14. What is the difference between `%MEM`, RSS and VSZ?
15. How would you determine which filesystem is full?
16. What is the difference between `df` and `du`?
17. Why would you check inode usage?
18. What would you investigate if `df` says the filesystem is full but `du` doesn't explain the usage?
19. Why shouldn't you immediately delete a large file?
20. Why shouldn't you immediately use `kill -9` on a high-CPU process?