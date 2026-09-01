
## Day 3 — Point 5: Processes

A **process** is a **program that is currently running**.

```
Program
   ↓
Running
   ↓
Process
```

Example:

```
sleep 100
```

Linux creates a running process for `sleep`.

### PID

Every running process gets a **PID (Process ID)**.

```
sleep 100 → PID 12345
```

Check processes:

```
ps -ef
```

### Program vs Process

```
Program  → Software/executable
Process  → Running instance of the program
PID      → ID of the running process
```

One program can have multiple processes:

```
nginx
 ├── PID 1010
 ├── PID 1011
 └── PID 1012
```

### Production importance

When an application has a problem, check its process:

```
Application problem
       ↓
Is the process running?
       ↓
What is its PID?
       ↓
CPU / memory usage?
       ↓
Is it stuck or consuming resources?
```

**Key point:**

> A process is a running instance of a program, and the PID identifies that process.


## Day 3 — Point 6: Signals

A **signal** is a message sent to a running process to tell it to perform an action.

```
Administrator
     ↓
  Signal
     ↓
  Process
```

### Common signals

```
SIGTERM (15) → Gracefully stop the process
SIGKILL (9)  → Forcefully stop the process
SIGINT  (2)  → Interrupt process
SIGHUP  (1)  → Often used to reload configuration
```

### Send a signal

```
kill -TERM <PID>
```

Example:

```
kill -TERM 2500
```

Force stop:

```
kill -KILL 2500
```

or:

```
kill -9 2500
```

### Production rule

Prefer:

```
kill -TERM <PID>
```

before:

```
kill -9 <PID>
```

`SIGTERM` gives the application an opportunity to shut down cleanly. `SIGKILL` cannot be caught or handled by the process and stops it immediately.

### Key point

> **`kill` does not always mean "kill the process"; it sends a signal to the process. The signal determines what action is requested.**


## Day 3 — Point 9: `htop`

`htop` is an **interactive real-time process monitoring tool**.

```
htop
```

It shows:

- CPU usage
- Memory usage
- Load information
- Running processes
- PID
- User
- CPU%
- Memory%
- Process state
- Command

### `htop` vs `top`

```
top
→ Basic, widely available process monitor

htop
→ More visual and interactive process monitor
```

`htop` is easier to navigate, sort, search, and inspect processes.

### Important process columns

```
PID     → Process ID
USER    → User running the process
PR      → Process priority
NI      → Nice value
VIRT    → Virtual memory
RES     → Resident memory currently in RAM
SHR     → Shared memory
S       → Process state
%CPU    → CPU usage
%MEM    → Memory usage
TIME+   → CPU time used
COMMAND → Process/command
```

### Production use

When investigating a slow server:

```
htop
 ↓
Check CPU / Memory
 ↓
Find resource-heavy process
 ↓
Identify PID and user
 ↓
Investigate the process
```

**Important:** `htop` is primarily a **monitoring/investigation tool**. Don't kill, renice, or otherwise modify processes from it unless you understand exactly what the process is and the impact of the action.

**Key point:**

> `top` and `htop` provide similar process information; `htop` provides a more interactive and easier-to-read interface.

## Day 3 — Point 10: `kill`

`kill` is used to **send a signal to a process using its PID**.

### Syntax

```
kill [signal] <PID>
```

### Gracefully stop a process

```
kill -TERM 2500
```

or:

```
kill -15 2500
```

`SIGTERM` asks the process to **terminate gracefully**.

### Force stop

```
kill -KILL 2500
```

or:

```
kill -9 2500
```

`SIGKILL` stops the process immediately and **cannot be handled by the process**.

### Check the process first

```
ps -p 2500 -f
```

Then send the appropriate signal.

### Production workflow

```
Identify PID
    ↓
Verify the process
    ↓
Send SIGTERM
    ↓
Check whether it stopped
    ↓
Use SIGKILL only if necessary
```

### Important

Don't use:

```
kill -9 <PID>
```

as your first choice.

A forced termination can prevent an application from performing its normal cleanup.

### Key point

> **`kill` does not mean "forcefully terminate." It sends a signal to a process. The signal determines what happens.**


## Day 3 — Point 11: `systemctl`

`systemctl` is used to **manage and inspect systemd services**.

### Check service status

```
systemctl status <service>
```

```
Shows → running / stopped / failed + service details
```

### Start / Stop

```
systemctl start <service>    # Start now
systemctl stop <service>     # Stop now
```

### Restart / Reload

```
systemctl restart <service>
systemctl reload <service>
```

```
restart → Stop + start the service
reload  → Reload configuration without a full restart
```

`reload` works only when the service supports configuration reload.

### Enable / Disable

```
systemctl enable <service>     # Start automatically at boot
systemctl disable <service>    # Don't start automatically at boot
```

Start now + enable at boot:

```
systemctl enable --now <service>
```

### Check current state

```
systemctl is-active <service>
systemctl is-enabled <service>
```

```
is-active  → Is it running now?
is-enabled → Will it start automatically at boot?
```

### Troubleshooting

Check service logs:

```
journalctl -u <service>
```

### Production workflow

```
Service problem
      ↓
systemctl status
      ↓
Check journalctl logs
      ↓
Identify cause
      ↓
Take appropriate action
      ↓
Verify service
```

**Important:** Don't blindly use `restart`. First understand why the service failed.

### Key distinction

```
start   → Start now
enable  → Start automatically at boot

stop    → Stop now
disable → Don't start automatically at boot

reload  → Reload configuration
restart → Stop + start
```

> **Production habit: `status → logs → diagnose → action → verify`.**


## Day 3 — Point 13: Journald

**Journald** is the systemd logging service that collects and stores logs.

```
Service / System
      ↓
systemd-journald
      ↓
Journal
      ↓
journalctl
```

### View logs

```
journalctl
```

### View logs for a service

```
journalctl -u <service>
```

Example:

```
journalctl -u ssh -n 20
```

```
-u ssh → SSH service logs
-n 20  → Latest 20 entries
```

### Useful commands

```
journalctl -u <service> -n 50
```

→ Latest 50 entries.

```
journalctl -u <service> -f
```

→ Follow new logs in real time.

```
journalctl -b
```

→ Logs from the current boot.

```
journalctl -b -1
```

→ Logs from the previous boot.

```
journalctl --since "2026-09-01 10:00:00"
```

→ Logs after a specific time.

```
journalctl -k
```

→ Kernel messages.

### Useful production examples

```
journalctl -u docker -n 50
journalctl -u NetworkManager -n 50
journalctl -u cron -n 50
journalctl -u ssh -n 50
```

### Production troubleshooting

```
Service problem
      ↓
systemctl status <service>
      ↓
journalctl -u <service>
      ↓
Find the error
      ↓
Identify the cause
      ↓
Take action
      ↓
Verify
```

### Key distinction

```
journald  → Collects/stores logs
journalctl → Reads/searches logs
```

> **Use Journald to find evidence about what happened to a service or system.**


## Day 3 — Point 14: Logs

**Logs** are records of events generated by the Linux system, services, and applications.

### Log locations

Traditional Linux logs are commonly stored under:

```
/var/log/
```

Useful examples:

```
/var/log/syslog      → General system messages
/var/log/auth.log    → Authentication and authorization events
```

### Read logs

```
less /var/log/syslog
```

```
tail -n 50 /var/log/syslog
```

```
tail -f /var/log/syslog
```

```
less    → Read large log files
tail    → Show latest lines
tail -f → Follow new entries in real time
```

### Search logs

```
grep -i "error" /var/log/syslog
```

```
grep -i "failed" /var/log/auth.log
```

Combine commands:

```
tail -n 100 /var/log/syslog | grep -i error
```

### Journald vs traditional logs

```
Journald
   ↓
journalctl

Traditional log files
   ↓
/var/log/
   ↓
less / tail / grep
```

Both may be required during production troubleshooting.

### Log rotation

Logs can grow continuously and consume disk space.

`logrotate` manages traditional log files by rotating and often compressing older logs.

Common files:

```
syslog
syslog.1
syslog.2.gz
```

### Production troubleshooting

```
Problem
  ↓
Identify service/application
  ↓
Find relevant logs
  ↓
Filter by time/error
  ↓
Correlate events
  ↓
Find cause
  ↓
Take action
  ↓
Verify
```

> **Production rule:** Don't just read logs. Find the **right log source**, narrow it by **service/time/event**, and use the evidence to identify the cause.


## Day 3 — Point 18: `vmstat`

`vmstat` = **Virtual Memory Statistics**.  
It gives a quick overview of **processes, memory, swap, I/O, system activity, and CPU**.

### Command

```
vmstat 1 5
```

```
1 → Take a sample every 1 second
5 → Take 5 samples
```

### Important columns

```
procs
r  → Runnable processes
b  → Blocked processes

memory
swpd  → Swap memory used
free  → Unused memory
buff  → Buffer memory
cache → Filesystem/page cache

swap
si → Swap in
so → Swap out

io
bi → Blocks read from disk
bo → Blocks written to disk

system
in → Interrupts handled by CPU per second
cs → Context switches per second

cpu
us → CPU used by user processes
sy → CPU used by kernel/system
id → CPU idle
wa → CPU waiting for I/O
st → CPU time taken by hypervisor
```

### Simple meaning of `in` and `cs`

```
in → CPU responds to system/hardware events
cs → CPU switches between processes/threads
```

Example:

```
in = 1754
→ About 1,754 interrupts/sec

cs = 1130
→ About 1,130 context switches/sec
```

### Production use

Run:

```
vmstat 1 5
```

to quickly identify whether a server may have:

```
CPU pressure
Memory/swap pressure
I/O pressure
Blocked processes
VM CPU steal
```

Then investigate further with:

```
CPU     → top / htop
Memory  → free
Disk I/O → iostat
Processes → ps / htop
```

> **Key point:** `vmstat` gives a quick overall view of server activity; use specialized tools to investigate the actual cause.