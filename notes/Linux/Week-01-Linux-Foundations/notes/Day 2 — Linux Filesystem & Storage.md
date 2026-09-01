### Point 1 — What Is a Filesystem?

- Why filesystems exist
- Storage vs filesystem
- Basic filesystem mental model

### Point 2 — Disk, Partition, Filesystem & Mount Point

- What each means
- How they relate
- `lsblk`
- `lsblk -f`

### Point 3 — Linux Filesystem Hierarchy

- `/`
- `/etc`
- `/var`
- `/home`
- `/tmp`
- `/usr`
- `/opt`
- `/root`
- `/boot`
- `/run`
- `/proc`
- `/sys`
- `/dev`

### Point 4 — Paths & Navigation

- Absolute path
- Relative path
- `.`
- `..`
- `pwd`
- `cd`
- `ls`

### Point 5 — Filesystem Types

- ext4
- XFS
- Other common filesystem types
- Why filesystem type matters
- How to identify it

### Point 6 — Inodes

- What an inode actually is
- File vs filename vs inode
- Inode exhaustion
- Why disk can have free GB but no inodes

### Point 7 — Filesystem Capacity Investigation

- `df`
- `df -h`
- `df -hT`
- Understanding filesystem usage
- Reading the output
- Production investigation

### Point 8 — Directory & File Usage

- `du`
- `du -h`
- `du -h --max-depth=1`
- `sort -hr`
- Finding the largest directories
- Drilling down systematically

### Point 9 — Finding Large Files

- `find`
- File-size filtering
- `-size`
- `-type f`
- Production use cases

### Point 10 — Mounts

- What mounting means
- Mount points
- `findmnt`
- `mount`
- Understanding mounted filesystems
- Why `/data` can be independent from `/`

### Point 11 — Symbolic Links

- What a symbolic link is
- `ln -s`
- How to identify one
- Production deployment examples
- Broken symlinks

### Point 12 — Hard Links

- What a hard link is
- Inode relationship
- Hard link vs symbolic link
- When you may encounter them

### Point 13 — Hidden Files & Directories

- `.` files
- `ls -la`
- Why hidden files matter
- Hidden files consuming storage

### Point 14 — Filesystem Permissions & Ownership — Introduction

- Owner
- Group
- Permissions
- Why permissions affect filesystem investigation
- Connection to production troubleshooting

### Point 15 — `df` vs `du`

- What each actually measures
- Why their numbers can differ
- How to decide which command to use

### Point 16 — Deleted Files Still Using Disk

- Open file descriptors
- Deleted files
- `lsof +L1`
- Why `df` can remain high while `du` looks normal

### Point 17 — Production Disk-Full Investigation

A complete generic scenario:

```
Alert
 ↓
Identify filesystem
 ↓
Check capacity
 ↓
Check inodes
 ↓
Identify mount
 ↓
Find large directories
 ↓
Find large files
 ↓
Identify cause
 ↓
Safe remediation
 ↓
Verification
```

### Point 18 — Safe Storage Cleanup

- What is safe to investigate
- What requires caution
- Log cleanup
- Temporary files
- Backups
- Application data
- Why `rm -rf` is dangerous
- Why finding a large file doesn't mean deleting it

### Point 19 — Storage Troubleshooting Scenarios

We'll work through scenarios such as:

- Filesystem 95% full
- Inodes 100% full
- `/data` full but `/` has space
- `df` and `du` disagree
- Logs growing unexpectedly
- Millions of small files
- Deleted file still consuming space

### Point 20 — Day 2 Practical Challenge & Assessment

You receive an **unknown Linux server/storage problem** and have to decide:

- What information to collect
- Which commands to use
- How to interpret the results
- What to investigate next
- What action would be unsafe
- How to verify the fix



## 1. What is a filesystem?

A **filesystem** is the system Linux uses to **organize and manage data on storage**.

A storage device by itself is simply storage capacity. Linux needs a filesystem to organize that storage into:

- Files
- Directories
- File metadata
- Permissions
- Ownership
- Timestamps
- File locations

### Basic mental model

```
Storage
   ↓
Filesystem
   ↓
Directories
   ↓
Files
```

For example:

```
500 GB Storage
      ↓
     ext4
      ↓
    /data
      ↓
 ├── application
 ├── logs
 ├── backup
 └── config
```

Another server could use:

```
500 GB Storage
      ↓
      XFS
      ↓
    /data
```

Both `ext4` and `XFS` are filesystem types.

# Day 2 — Point 2: Disk, Partition, Filesystem & Mount Point

## 1. Disk

A **disk** is a storage device presented to Linux.

Examples:

```
/dev/sda
/dev/sdb
/dev/nvme0n1
```

Think:

> **Disk = storage device**

---

## 2. Partition

A disk can be divided into smaller sections called **partitions**.

Example:

```
/dev/sda
├── /dev/sda1
└── /dev/sda2
```

Here:

```
/dev/sda  → Disk
/dev/sda1 → Partition
/dev/sda2 → Partition
```

A partition is a section of a disk. It is **not itself a filesystem**.

---

## 3. Filesystem

A filesystem organizes and manages files and directories on storage.

A filesystem can be created on a partition.

Example:

```
/dev/sda2
    ↓
   ext4
```

Here:

```
/dev/sda2 → Partition
ext4      → Filesystem
```

Other filesystem types include:

```
XFS
Btrfs
```

The filesystem is selected when the filesystem is created. An OS installer may choose a default, but it can often be changed during installation or configuration.

---

## 4. Mount Point

A **mount point** is a directory where Linux makes a filesystem accessible.

Example:

```
/dev/sda2
    ↓
   ext4
    ↓
    /
```

Here:

```
/ = Mount Point
```

Another example:

```
/dev/sdb1
    ↓
    XFS
    ↓
   /data
```

Here:

```
/data = Mount Point
```

When you access:

```
cd /data
```

you are accessing the filesystem mounted at `/data`.

---

## 5. Common Storage Relationship

A common Linux setup looks like:

```
Disk
 ↓
Partition
 ↓
Filesystem
 ↓
Mount Point
 ↓
Files & Directories
```

Example:

```
/dev/sda
   ↓
/dev/sda2
   ↓
ext4
   ↓
/
```

Another:

```
/dev/sdb
   ↓
/dev/sdb1
   ↓
XFS
   ↓
/data
```

---

## 6. Important: This Is Not the Only Possible Architecture

Do **not** assume every Linux server must have:

```
Disk → Partition → Filesystem → Mount
```

A filesystem can be placed directly on a block device, and storage can also use additional layers such as:

```
LVM
RAID
ZFS
Btrfs
```

For example:

```
Disk
 ↓
Partition
 ↓
LVM
 ↓
Logical Volume
 ↓
Filesystem
 ↓
Mount Point
```

We will learn these storage layers separately.

The important point is:

> **The disk-to-partition-to-filesystem model is common, but it is not universal.**

---

## 7. How to Discover the Storage Structure

Do not assume the layout of an unfamiliar server.

Use:

```
lsblk -f
```

This helps identify:

- Block devices
- Partitions
- Filesystem types
- Mount points

You can also use:

```
findmnt
```

and:

```
df -hT
```

to understand mounted filesystems and their usage.

---

## 8. Creating a Filesystem

A filesystem can be created manually.

For example:

```
mkfs.ext4 /dev/sdb1
```

creates an ext4 filesystem.

Or:

```
mkfs.xfs /dev/sdb1
```

creates an XFS filesystem.

### Production warning

`mkfs` is a **destructive operation** when used on a device containing data.

Never run it on a production device unless you have verified the target and have an approved change/recovery plan.

---

## 9. Production Mental Model

When you receive an unfamiliar Linux server, don't assume its storage architecture.

First discover it:

```
What storage exists?
       ↓
What partitions/layers exist?
       ↓
What filesystem exists?
       ↓
Where is it mounted?
       ↓
What data is stored there?
```

### Core relationship

```
Disk
 ↓
Partition / Storage Layer
 ↓
Filesystem
 ↓
Mount Point
 ↓
Files & Directories
```

**Key takeaway:** A disk, partition, filesystem, and mount point are four different concepts. Understanding their relationship is essential before performing storage administration or troubleshooting.



# Day 2 — Point 3: Linux Filesystem Hierarchy

The goal of this point is **not to memorize every Linux directory**.

The goal is:

> When you enter an unfamiliar Linux server and see `/etc`, `/var`, `/opt`, `/usr`, `/run`, etc., you should understand what kind of data you are likely to find there and why it matters.

We will first understand the hierarchy, then you will check it on your server. **We won't create the final notes until you've understood Point 3.**

---

## 1. Start with `/`

Linux has a single top-level directory:

```
/
```

This is called the **root of the filesystem hierarchy**.

Everything is organized underneath it:

```
/
├── boot
├── dev
├── etc
├── home
├── opt
├── proc
├── root
├── run
├── sys
├── tmp
├── usr
└── var
```

Important:

```
/       → filesystem root
/root   → root user's home directory
```

They are **not the same thing**.

---

# 2. `/etc` — Configuration

Think:

> **`/etc` = system and service configuration**

Examples:

```
/etc/hosts
/etc/fstab
/etc/ssh/
/etc/systemd/
/etc/nginx/
```

If you need to understand how a service is configured, `/etc` is often one of the places you investigate.

### Production example

Suppose an SSH configuration problem exists.

You may investigate:

```
/etc/ssh/
```

Suppose a web server is installed.

You may find configuration under:

```
/etc/nginx/
```

But don't assume every application uses `/etc`.

**Discover the actual configuration location.**

---

# 3. `/var` — Variable Data

Think:

> **`/var` = data that changes during normal system operation**

Common areas:

```
/var/log
/var/lib
/var/cache
/var/spool
```

This is extremely important in production because these directories can grow.

### Example

Logs:

```
/var/log
```

Application/service state:

```
/var/lib
```

Caches:

```
/var/cache
```

This is one reason `/var` frequently becomes relevant during disk investigations.

---

# 4. `/home` — User Home Directories

Normal users commonly have home directories here:

```
/home/alice
/home/bob
/home/user
```

A user's personal working files may live there.

For example:

```
/home/alice/
├── documents
├── scripts
└── projects
```

In production, don't assume `/home` is always small.

Users can accumulate:

- Large files
- Downloads
- Build artifacts
- Hidden directories
- Application-related files

---

# 5. `/root` — Root User's Home

This is the home directory of the `root` user:

```
/root
```

Remember:

```
/       = filesystem root
/root   = root user's home
```

This distinction is important.

---

# 6. `/tmp` — Temporary Data

`/tmp` is intended for temporary files.

Applications and users may create temporary data there.

Example:

```
/tmp/
├── temporary-file
├── application-temp
└── ...
```

### Production warning

Do **not** assume:

> "Everything under `/tmp` can be deleted."

A running application may actively depend on files there.

Before cleaning anything, understand:

```
Who created it?
Is it being used?
What process owns it?
Why is it there?
```

We'll cover safe cleanup later.

---

# 7. `/usr` — User-Space Software

`/usr` contains a large portion of the operating system's user-space programs, libraries and supporting files.

Common directories:

```
/usr/bin
/usr/sbin
/usr/lib
/usr/share
```

For example:

```
/usr/bin/
```

contains many executable programs.

Important:

> `/usr` does **not** mean "users' personal files."

User home directories are normally under `/home`.

---

# 8. `/opt` — Optional / Third-Party Software

`/opt` is commonly used for optional or third-party application software.

Example:

```
/opt/my-application
/opt/company-tool
```

You may encounter application installations such as:

```
/opt/application/
├── bin
├── config
├── logs
└── lib
```

But this is a convention, not a guarantee.

On an unfamiliar server:

> **Inspect; don't assume.**

---

# 9. `/boot` — Boot Files

`/boot` contains files needed during the system boot process.

You may find:

- Linux kernel images
- Initial RAM filesystem images
- Bootloader-related files

Production relevance:

If `/boot` becomes full, future kernel/package operations can fail.

Don't randomly delete files from `/boot`.

---

# 10. `/dev` — Device Files

`/dev` contains device representations exposed to Linux.

Examples:

```
/dev/sda
/dev/sdb
/dev/null
/dev/random
```

You already saw:

```
/dev/sda
```

during Point 2.

This is why `/dev` is important when working with storage and hardware.

---

# 11. `/proc` — Kernel and Process Information

`/proc` is a **virtual filesystem**.

It does not represent normal disk files in the same way `/home` does.

It exposes information about:

- Processes
- Kernel
- CPU
- Memory
- System state

Examples:

```
/proc/cpuinfo
/proc/meminfo
/proc/<PID>/
```

For example:

```
cat /proc/meminfo
```

can expose memory-related information.

We'll use `/proc` much more when we get into deeper Linux troubleshooting.

---

# 12. `/sys` — Kernel / Device Information

`/sys` is also a virtual filesystem.

It exposes information about:

- Hardware
- Devices
- Kernel subsystems
- System configuration interfaces

For now, remember:

```
/proc → process/kernel information

/sys  → device/kernel/system information
```

We will go deeper later.

---

# 13. `/run` — Runtime Data

`/run` contains runtime information created during the current boot.

You may find things such as:

- PID files
- Unix sockets
- Runtime service information

Think:

> **`/run` = current system runtime state**

It is not intended to be normal permanent application storage.

---

# 14. `/srv` — Service Data

`/srv` can be used for data served by system services.

For example, depending on the system:

```
/srv/www
/srv/ftp
```

You may encounter it, but don't assume applications must use `/srv`.

---

# 15. Important Production Mental Model

Don't memorize:

```
/etc = this
/var = this
/opt = this
```

as absolute rules.

Instead:

> **These directories have standard purposes and conventions, but real systems can have custom layouts.**

When investigating an unfamiliar server:

```
See directory
      ↓
Understand its standard purpose
      ↓
Inspect what's actually there
      ↓
Identify what application/service uses it
      ↓
Then make a decision
```

---

# 16. Now Check Your Server

Run **only these commands** for Point 3:

```
ls -ld / /etc /var /home /root /tmp /usr /opt /boot /dev /proc /sys /run /srv
```

Then:

```
ls /
```

You don't need to send everything if it's huge.



# Day 2 — Point 4: Paths & Navigation

## 1. What Is a Path?

A **path** tells Linux the location of a file or directory in the filesystem.

Example:

```
/etc/ssh
```

means:

```
/
└── etc
    └── ssh
```

---

## 2. Absolute Path

An **absolute path starts from `/`**, the root of the filesystem.

Examples:

```
/etc/hosts
/var/log
/home/user
/opt/application
```

An absolute path always identifies the location from the filesystem root, regardless of your current directory.

Example:

```
Current directory:
/home/user

Absolute path:
/etc/hosts
```

`/etc/hosts` still refers to the same location.

---

## 3. Relative Path

A **relative path is interpreted from your current directory**.

Suppose:

```
pwd
```

returns:

```
/home/user
```

Then:

```
cd projects
```

means:

```
/home/user/projects
```

because `projects` is relative to the current directory.

### Difference

```
Absolute path:
    /home/user/projects

Relative path:
    projects
```

---

## 4. `pwd` — Print Working Directory

```
pwd
```

Shows your current location.

Example:

```
$ pwd
/home/user/projects
```

### Production use

Before working with files or making changes, confirm where you are:

```
pwd
```

This helps prevent operating on the wrong directory.

---

## 5. `ls` — List Directory Contents

Basic:

```
ls
```

Detailed information:

```
ls -l
```

Include hidden files:

```
ls -la
```

Human-readable file sizes:

```
ls -lh
```

Common combination:

```
ls -lah
```

---

## 6. `cd` — Change Directory

Move using an absolute path:

```
cd /var/log
```

Move using a relative path:

```
cd logs
```

Go to your home directory:

```
cd
```

or:

```
cd ~
```

---

## 7. `.` — Current Directory

`.` represents the current directory.

Example:

```
ls .
```

means:

> List the current directory.

You may also see:

```
./script.sh
```

which refers to `script.sh` in the current directory.

---

## 8. `..` — Parent Directory

`..` represents the parent directory.

If you are here:

```
/home/user/projects
```

then:

```
cd ..
```

moves to:

```
/home/user
```

You can move up multiple levels:

```
cd ../..
```

---

## 9. Basic Navigation Pattern

A useful navigation pattern is:

```
pwd
ls -lah
cd /path
pwd
ls -lah
```

The thinking is:

```
Where am I?
     ↓
What is here?
     ↓
Where do I want to go?
     ↓
Move there
     ↓
Confirm my location
```

---

## 10. Production Safety

Before modifying files on an unfamiliar server:

```
pwd
ls -lah
```

Confirm the directory and target carefully.

### Core principle

> **Know where you are before you act.**

---

## Key Commands

|Command|Purpose|
|---|---|
|`pwd`|Show current directory|
|`ls`|List directory contents|
|`ls -lah`|Detailed listing including hidden files|
|`cd /path`|Move to an absolute path|
|`cd directory`|Move using a relative path|
|`cd ..`|Move to parent directory|
|`cd`|Go to home directory|

### Core Mental Model

```
Absolute path
    ↓
Starts from /

Relative path
    ↓
Starts from current directory

pwd
    ↓
Where am I?

ls
    ↓
What is here?

cd
    ↓
Where do I want to go?

.
    ↓
Current directory

..
    ↓
Parent directory
```


# Day 2 — Point 5: Filesystem Types

A **filesystem type** defines how Linux organizes and manages data on storage.

### Common filesystem types

|Filesystem|Basic use|
|---|---|
|**ext4**|Common general-purpose Linux filesystem|
|**XFS**|Common in enterprise Linux environments|
|**Btrfs**|Supports features such as snapshots and subvolumes|
|**SquashFS**|Compressed, read-only filesystem; commonly seen with Snap|

### Check filesystem type

```
lsblk -f
```

or:

```
df -hT
```

Look at the **FSTYPE / Type** column.

Example:

```
/dev/sda2   ext4   /
/dev/sdb1   xfs    /data
```

### Production point

Don't assume which filesystem a server uses.

**Check the filesystem type before performing filesystem-specific operations.**

For example:

```
XFS  → xfs_growfs
ext4 → resize2fs
```

We'll learn those operations later.

### Remember

```
ext4     → common Linux filesystem
XFS      → enterprise Linux filesystem
SquashFS → compressed/read-only
FSTYPE   → tells you the filesystem type
```

# Day 2 — Point 6: Inodes

An **inode** is a filesystem data structure that stores metadata about a file or directory.

It stores information such as:

- Owner and group
- Permissions
- File size
- Timestamps
- File type
- Location/reference to the file's data

The **filename is not normally stored in the inode**.

### Check an inode number

```
ls -i /etc/hosts
```

Example:

```
123456 /etc/hosts
```

`123456` is the inode number.

### Check inode usage

```
df -ih
```

This shows:

- Total inodes
- Used inodes
- Free inodes
- Inode usage %

### Production importance

A filesystem has both:

```
Disk space
+
Inode capacity
```

A server can have free disk space but still be unable to create files if all inodes are exhausted.

Example:

```
Disk usage:    40%
Inode usage:  100%
```

A common cause is **a very large number of small files**.

### Remember

```
df -h   → disk space usage
df -i   → inode usage
ls -i   → inode number
```

**Key point:** Free disk space does not always mean the filesystem can create more files.


# Day 2 — Point 7: Filesystem Capacity (`df`)

`df` shows **filesystem disk-space usage**.

### Basic command

```
df
```

Shows sizes mainly as block counts.

### Human-readable

```
df -h
```

`-h` = human-readable sizes such as `G`, `M`, `T`.

### Show filesystem type

```
df -T
```

`-T` = show filesystem type.

### Recommended production command

```
df -hT
```

Shows:

- Filesystem/device
- Filesystem type
- Total size
- Used space
- Available space
- Usage %
- Mount point

Example:

```
Filesystem  Type  Size  Used Avail Use% Mounted on
/dev/sda2   ext4  200G   60G  140G  30% /
/dev/sdb1   xfs   500G  400G  100G  80% /data
```

### Production use

Use `df -hT` to quickly determine:

> **Which filesystem is filling up, how much space is available, what filesystem type it uses, and where it is mounted.**

```
df -h   → capacity in readable format
df -T   → capacity + filesystem type
df -hT  → readable capacity + filesystem type
```

**Important:** `df` tells you **which filesystem is full**, not **which files/directories are consuming the space**. `du` is used for that investigation.

# Day 2 — Point 8: Directory & File Usage (`du`)

`du` shows **how much disk space files and directories are using**.

### Basic

```
du -h /var
```

`-h` = human-readable sizes.

### Directory total

```
du -sh /var
```

`-s` = show only the total.

### See usage by subdirectory

```
du -h --max-depth=1 /var
```

Shows the size of `/var` and its immediate subdirectories.

### Production-style command

```
du -h --max-depth=1 /var | sort -hr
```

This shows the **largest directories first**.

Example:

```
120G    /var
80G     /var/lib
30G     /var/log
8G      /var/cache
2G      /var/tmp
```

You can then investigate the largest directory:

```
du -h --max-depth=1 /var/lib | sort -hr
```

Continue drilling down until you identify where the space is being consumed.

### `df` vs `du`

```
df → Which filesystem is full?
du → Which directories/files are using the space?
```

### Production workflow

```
df -hT
   ↓
Identify full filesystem
   ↓
du -h --max-depth=1 <mount-point> | sort -hr
   ↓
Find largest directory
   ↓
Drill down
```

**Key point:** `du` helps identify **where the disk space is being consumed**; it does not tell you which filesystem has available capacity—that is `df`'s job.

# Day 2 — Point 9: Finding Large Files

Use `find` to identify **individual files consuming significant disk space**.

### Production command

```
find /var -xdev -type f -size +1G -exec ls -lh {} \;
```

### Meaning

```
/var       → Search starting here
-xdev      → Don't cross into another filesystem
-type f    → Find regular files only
-size +1G  → Files larger than 1 GB
-exec      → Run a command on each matching file
ls -lh     → Show file details with readable size
{}         → Matching file
\;         → End of -exec command
```

Example result:

```
-rw-r--r-- 1 root root 4.2G ... /var/log/application.log
```

### Other size filters

```
find /var -xdev -type f -size +500M
find /var -xdev -type f -size +10G
```

### Production workflow

```
df -hT
   ↓
Identify full filesystem
   ↓
du
   ↓
Find large directory
   ↓
find
   ↓
Find large files
```

**Important:** Finding a large file does **not** mean it is safe to delete it. First identify what application/service owns it and why it is large.

# Day 2 — Point 10: `df` vs `du`

### `df`

```
df -hT
```

Shows **filesystem-level disk usage**.

Answers:

> Which filesystem is full, and how much space is available?

```
df → Filesystem usage
```

---

### `du`

```
du -xhd1 /var | sort -hr
```

Shows **space used by directories/files**.

Answers:

> Which directories are consuming the space?

```
du → Directory/file usage
```

### `sort -hr`

```
-h → Understand human-readable sizes
-r → Largest → smallest
```

---

### Production investigation

```
df -hT
   ↓
Identify full filesystem
   ↓
du -xhd1 <mount-point> | sort -hr
   ↓
Find largest directory
   ↓
Drill down
```

### Example

```
df -hT
/data → 90% full
```

Then:

```
du -xhd1 /data | sort -hr
```

Result:

```
200G  /data
120G  /data/logs
60G   /data/backup
20G   /data/app
```

Now you know where the space is being consumed.

### Key difference

```
df → How full is the filesystem?
du → Where is the space being used?
```

**Important:** If `df` and `du` show significantly different usage, don't assume either is wrong. There can be reasons such as deleted files still held open by processes. We will discuss that separately later.


# Day 2 — Point 11: Mount Management

## What is Mounting?

**Mounting** means attaching a filesystem to a directory so Linux can access it.

```
Block Device
     ↓
Filesystem
     ↓
Mount
     ↓
Directory
```

Example:

```
/dev/sdb1
    ↓
   XFS
    ↓
  /data
```

Here `/data` is the **mount point**.

---

## Check Mounted Filesystems

```
findmnt
```

Check a specific mount:

```
findmnt /
```

Also useful:

```
df -hT
```

---

## Mount a Filesystem

Create a mount point:

```
mkdir /data
```

Mount the filesystem:

```
mount /dev/sdb1 /data
```

Verify:

```
findmnt /data
```

or:

```
df -hT /data
```

---

## Unmount

```
umount /data
```

If the filesystem is busy, investigate before taking action:

```
lsof +D /data
```

or:

```
fuser -vm /data
```

Do not blindly kill processes just to make the unmount succeed.

---

## Persistent Mounts

A manually mounted filesystem may not automatically be mounted after reboot.

Persistent mount configuration is commonly stored in:

```
/etc/fstab
```

UUIDs can be checked with:

```
lsblk -f
```

Example:

```
UUID=xxxx-xxxx  /data  xfs  defaults  0  0
```

After changing `/etc/fstab`, test before rebooting:

```
mount -a
```

Then verify:

```
findmnt
df -hT
```

### Production rule

> **Never make an `/etc/fstab` change and immediately reboot without testing the configuration.**

### Key commands

```
findmnt    → Inspect mounts
mount      → Mount a filesystem
umount     → Unmount a filesystem
lsblk -f   → Identify filesystem/UUID
df -hT     → Verify filesystem and usage
mount -a   → Test `/etc/fstab` entries
```

**Core mental model:**

```
Device → Filesystem → Mount Point → Files & Directories
```


# Day 2 — Point 12: Symbolic Links

A **symbolic link (symlink)** is a filesystem shortcut/reference that points to another file or directory.

Example:

```
/bin → /usr/bin
```

`/bin` is the symlink, and `/usr/bin` is the target.

### Identify a symlink

```
ls -l /bin
```

A symlink starts with:

```
l
```

Example:

```
lrwxrwxrwx ... /bin -> usr/bin
```

### Check the target

```
readlink /bin
```

For the resolved path:

```
readlink -f /bin
```

### Broken symlink

A symlink whose target no longer exists is called a **broken/dangling symlink**.

```
/app/current → /app/releases/v5
                         ↓
                    does not exist
```

### Production use

Symlinks are commonly used for application deployments:

```
/app/releases/v1
/app/releases/v2
/app/releases/v3

/app/current → /app/releases/v3
```

The application uses `/app/current`, while the actual release can be changed behind it.

### Remember

```
Symbolic link → Shortcut/reference
ls -l         → Identify symlink
readlink      → Check target
Broken link   → Target does not exist
```

**Production rule:** A symlink is only a reference; it does not create a copy of the target.

# Day 2 — Point 13: Hard Links

A **hard link** is another filename that points to the **same inode and file data**.

```
file1 ─┐
       ├── same inode → data
file2 ─┘
```

### Create a hard link

```
ln file1 file2
```

### Check inode numbers

```
ls -li file1 file2
```

Both files will have the **same inode number**.

### Important behavior

If one filename is deleted:

```
rm file1
```

the data still exists through:

```
file2
```

because another hard link still references the same inode.

### Hard Link vs Symbolic Link

```
Hard link:
file1 ─┐
       ├── same inode → data
file2 ─┘

Symbolic link:
link → target → inode → data
```

### Important limitations

Hard links generally:

- Cannot cross filesystem boundaries.
- Cannot normally be created for directories by regular users.

**Key point:** A hard link is **another name for the same underlying file**, not a separate copy.


# Day 2 — Point 14: Hidden Files

A **hidden file or directory** is one whose name starts with `.`.

Examples:

```
.bashrc
.profile
.ssh
.config
```

Normal listing:

```
ls
```

does not show hidden files.

Show hidden files:

```
ls -la
```

### Example

```
touch .config
ls
```

`.config` is not displayed.

```
ls -la
```

`.config` is displayed.

### Production example

```
~/.ssh
```

is a hidden directory commonly used for SSH configuration and keys.

### Important

> **Hidden does not mean secure.** It only means the name starts with `.` and is excluded from normal `ls` output.

```
ls     → normal files/directories
ls -la → includes hidden files/directories
```


# Day 2 — Point 15: Permissions & Ownership

Linux controls access to files and directories using **ownership and permissions**.

### 1. Check permissions

```
ls -l file.txt
```

Example:

```
-rw-r--r-- 1 baji developers 1024 Aug 28 file.txt
```

### 2. Permission groups

```
-rw-r--r--
 ↑   ↑   ↑
 │   │   └── Others
 │   └────── Group
 └────────── Owner
```

Permissions:

```
r → read
w → write
x → execute
```

So:

```
rw- → read + write
r-- → read only
r-x → read + execute
```

### 3. Ownership

Example:

```
-rw-r--r-- 1 baji developers ...
             ↑     ↑
           owner  group
```

- **Owner** → user who owns the file
- **Group** → group associated with the file
- **Others** → everyone else

### 4. Change permissions

```
chmod 640 file.txt
```

Common numeric permissions:

```
r = 4
w = 2
x = 1
```

Example:

```
640
│││
││└── Others: 0
│└─── Group:  4 (read)
└──── Owner:  6 (read + write)
```

### 5. Change ownership

```
chown user file.txt
```

Change owner and group:

```
chown user:group file.txt
```

Change group only:

```
chgrp group file.txt
```

### Production rule

Don't blindly use:

```
chmod -R 777
```

or change ownership without understanding which service/user needs access.

**Incorrect permissions can cause application failures; excessive permissions can create security risks.**

### Remember

```
ls -l       → Check permissions & ownership
chmod       → Change permissions
chown       → Change owner/group
chgrp       → Change group

r = read
w = write
x = execute
```

**Key point:** Permissions determine **who can access or modify a file**, while ownership determines **which user and group the permissions apply to**.

# Day 2 — Point 16: ACLs

**ACL = Access Control List**

ACLs allow you to give **additional permissions to specific users or groups** beyond the normal owner/group/others permissions.

### Check ACL

```
getfacl file.txt
```

### Give a specific user permission

```
setfacl -m u:manager:r-- file.txt
```

Meaning:

```
u:manager → user named manager
r--        → read permission
```

### Verify

```
getfacl file.txt
```

### Identify a file with ACL

```
ls -l file.txt
```

If you see:

```
-rw-r-----+
          ↑
       ACL exists
```

`+` indicates additional ACL entries.

### Why ACLs are useful

Normal permissions:

```
Owner
Group
Others
```

ACLs allow more specific access:

```
Owner
Group
Specific user
Specific group
Others
```

### Production example

Give an operations user read-only access to an application log without changing the file's existing ownership:

```
setfacl -m u:operations:r-- application.log
```

### Important

ACLs provide **more granular access control**, but they can make permission troubleshooting more complex.

When access behaves unexpectedly, check:

```
getfacl file.txt
```

**Key point:** ACLs allow you to give specific users or groups additional permissions without changing the normal owner/group structure.


# Day 2 — Point 17: Filesystem Expansion & Resizing

**Filesystem expansion** means increasing the filesystem size so it can use additional storage that has already been made available underneath it.

### Important concept

```
Storage increased
      ↓
Underlying device/partition/LV increased
      ↓
Filesystem expanded
      ↓
New space becomes usable
```

Increasing the disk **does not automatically mean** the filesystem has increased.

### Example

Before:

```
Disk       → 100 GB
Partition  → 100 GB
Filesystem → 100 GB
/data      → 100 GB
```

After disk expansion:

```
Disk       → 200 GB
Partition  → 200 GB
Filesystem → 100 GB
/data      → 100 GB
```

The filesystem still needs to be expanded.

### Filesystem-specific commands

```
XFS   → xfs_growfs
ext4  → resize2fs
```

Example:

```
xfs_growfs /data
```

or:

```
resize2fs /dev/sda2
```

### Important

These commands **do not create additional storage**.

They only allow the filesystem to use space already available underneath it.

### Production mindset

Before resizing, identify the storage layers:

```
lsblk -f
```

Understand:

```
Disk
 ↓
Partition / LVM
 ↓
Filesystem
 ↓
Mount point
```

Then determine **which layer actually needs to be expanded**.

> **Increasing storage ≠ increasing the filesystem.**

**XFS → `xfs_growfs` | ext4 → `resize2fs`**



# Day 2 — Point 18: LVM

**LVM (Logical Volume Manager)** provides a flexible storage-management layer between physical storage and the filesystem.

### LVM structure

```
Disk
 ↓
Partition
 ↓
PV
 ↓
VG
 ↓
LV
 ↓
Filesystem
 ↓
Mount Point
```

### Main components

**PV — Physical Volume**

Physical storage prepared for LVM.

```
/dev/sdb1 → PV
```

**VG — Volume Group**

A storage pool made from one or more PVs.

```
PV1 + PV2 → VG
```

**LV — Logical Volume**

A virtual block device allocated from the VG.

```
VG → LV
```

### Example

```
/dev/sdb = 500 GB
       ↓
/dev/sdb1
       ↓
PV
       ↓
VG = 500 GB
       ↓
LV = 200 GB
       ↓
XFS
       ↓
/data
```

The remaining **300 GB** can remain free in the VG and be allocated later.

### Check LVM configuration

```
pvs
vgs
lvs
```

### Why LVM is useful

LVM provides **flexible storage allocation and expansion**.

Example:

```
VG = 500 GB

LV1 = 200 GB → /data
LV2 = 100 GB → /backup
Free = 200 GB
```

Later, free VG space can be allocated to an LV when required.

### Key point

```
PV → Physical storage
VG → Storage pool
LV → Allocated virtual storage
Filesystem → Organizes data
Mount point → Where it is accessed
```

**Production mental model:**

> LVM separates physical storage from logical storage, making storage allocation and expansion more flexible.

# Day 2 — Point 19: LVM Storage Expansion

LVM allows a **Logical Volume (LV)** to be increased when more storage is required.

### Basic flow

```
VG has free space
      ↓
Extend LV
      ↓
Grow filesystem
      ↓
Verify
```

### XFS example

```
LV = 100 GB
Filesystem = 100 GB
```

Extend the LV:

```
lvextend -L +100G /dev/vgname/lvname
```

Now:

```
LV = 200 GB
Filesystem = 100 GB
```

Grow the XFS filesystem:

```
xfs_growfs /mountpoint
```

Now:

```
LV = 200 GB
Filesystem = 200 GB
```

### ext4 example

Extend the LV:

```
lvextend -L +100G /dev/vgname/lvname
```

Then grow the filesystem:

```
resize2fs /dev/vgname/lvname
```

Now:

```
LV = 200 GB
Filesystem = 200 GB
```

### Verify

```
lvs
df -hT
lsblk -f
```

### Production workflow

```
Check current storage
        ↓
Confirm VG has free space
        ↓
Extend LV
        ↓
Grow filesystem
        ↓
Verify new size
```

### Important distinction

```
lvextend      → increases LV
xfs_growfs    → grows XFS filesystem
resize2fs     → grows ext4 filesystem
df -hT        → verifies filesystem size
```

> **Increasing the LV does not automatically mean the filesystem has been expanded.**

**Production rule:** Always verify the storage layout and available VG space before changing an LV.


# Day 2 — Point 20: Filesystem Shrinking & Risks

**Filesystem shrinking** means reducing the size of an existing filesystem.

Example:

```
Before:
Filesystem = 200 GB

After:
Filesystem = 100 GB
```

## Growing vs shrinking

```
Growing:
100 GB → 200 GB
Usually safer.

Shrinking:
200 GB → 100 GB
Riskier because existing data may occupy the space being removed.
```

## XFS

**XFS cannot be shrunk in place.**

There is no `xfs_shrinkfs` equivalent to `xfs_growfs`.

If an XFS filesystem needs to become smaller, the usual approach is:

```
Backup data
    ↓
Create smaller filesystem
    ↓
Restore/migrate data
    ↓
Use the smaller filesystem
```

## ext4

**ext4 supports shrinking**, but it requires a careful procedure and filesystem checks.

Do not simply reduce the underlying LV/partition first.

Conceptually:

```
Filesystem
    ↓
Shrink filesystem
    ↓
Shrink LV/partition
```

The filesystem must be reduced **before** reducing the underlying storage layer.

## Why shrinking is dangerous

Suppose:

```
LV       = 200 GB
Filesystem = 200 GB
Data     = 150 GB
```

If you reduce the LV directly:

```
LV = 100 GB
```

while the filesystem still expects 200 GB, filesystem data/metadata can be cut off.

This can result in:

- Data loss
- Filesystem corruption
- Application failure
- Potential inability to mount the filesystem

## Production rule

**Never reduce the underlying device/LV/partition before safely reducing the filesystem.**

Before a shrink operation:

```
Check filesystem type
        ↓
Check actual data usage
        ↓
Verify backup/recovery
        ↓
Plan maintenance/downtime if required
        ↓
Shrink filesystem (if supported)
        ↓
Shrink underlying storage
        ↓
Verify
```

## Important commands

Check the filesystem:

```
lsblk -f
```

Check usage:

```
df -hT
```

Check LVM:

```
lvs
```

For XFS:

```
xfs_growfs → Grow
No in-place XFS shrink
```

For ext4:

```
resize2fs → Can grow and can shrink when used correctly
```

## Key comparison

|Operation|XFS|ext4|
|---|---|---|
|Grow|✅|✅|
|Shrink in place|❌|✅|
|Main resize tool|`xfs_growfs`|`resize2fs`|

### Remember

> **Growing adds space; shrinking removes space. Shrinking is inherently more dangerous because you are removing storage that may contain filesystem data.**

For **production**, don't treat shrinking as a routine operation. If XFS must become smaller, plan a **migration/rebuild approach** rather than looking for an in-place shrink command.

# Day 2 — Point 21: Disk Health & SMART

**SMART** = Self-Monitoring, Analysis and Reporting Technology.

It provides health information reported by storage devices.

### Identify disks

```
lsblk -d -o NAME,SIZE,MODEL,ROTA,TYPE
```

### Check SMART health

```
sudo smartctl -H /dev/sda
```

### Detailed SMART information

```
sudo smartctl -a /dev/sda
```

### Important SMART attributes

```
Reallocated_Sector_Ct
Current_Pending_Sector
Offline_Uncorrectable
```

These can indicate potential disk problems.

### Important production consideration

First determine whether the OS sees a **physical disk or virtual disk**.

For example:

```
Physical server
    ↓
Physical disk
    ↓
SMART can provide hardware health information
```

For a VM:

```
Physical machine
    ↓
VirtualBox
    ↓
Virtual disk
    ↓
/dev/sda
```

The guest OS may not have access to the underlying physical disk's SMART information.

### Key point

> **Disk capacity and disk health are different.**

```
df -hT  → Filesystem capacity
df -i   → Inode capacity
smartctl → Disk health information
```

**Production rule:** Before relying on SMART, determine whether you're checking a physical disk or a virtualized storage device.

# Day 2 — Point 22: Disk I/O — `r/s` & `w/s`

`iostat` uses these metrics to show **I/O operations per second**.

### `r/s`

**Read operations per second.**

Example from your server:

```
r/s = 1.34
```

Means the disk handled approximately **1.34 read operations per second** during that sample.

### `w/s`

**Write operations per second.**

Your output showed:

```
w/s = 9.96
```

Means approximately **9.96 write operations per second** during that sample.

### Example

```
r/s = 100
w/s = 50
```

Means:

```
100 read I/O operations/second
50 write I/O operations/second
```

### Important

`r/s` and `w/s` measure **number of I/O operations**, not how much data was transferred.

For data volume, look at:

```
rkB/s → KB read per second
wkB/s → KB written per second
```

### Remember

```
r/s   → Read operations/sec
w/s   → Write operations/sec
rkB/s → Read throughput
wkB/s → Write throughput
```

**Production point:** High `r/s` or `w/s` alone does **not** mean the disk is unhealthy or overloaded. You must also consider latency, queue depth, throughput, and `%util`.