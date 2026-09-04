
## Week 2 — Point 1: IP Addresses

An **IP address** identifies a device/network interface on a network so other devices can communicate with it.

### IPv4

Common format:

```
192.168.1.10
```

- 4 numbers separated by `.`
- Each number: `0–255`

### IPv6

Newer address format:

```
2001:db8::10
```

IPv6 provides a much larger address space than IPv4.

### IP address and network interface

An IP address is assigned to a **network interface**.

Check on Linux:

```
ip addr
```

Short format:

```
ip -br addr
```

Example:

```
eth0    UP    10.10.60.124/24
```

```
eth0          → Network interface
10.10.60.124  → IP address
/24           → Network prefix
```

### A server can have multiple IPs

```
eth0 → 10.10.60.124
eth1 → 192.168.10.20
```

### Production importance

For communication between servers:

```
Source server
     ↓
Source IP
     ↓
Network
     ↓
Destination IP
     ↓
Destination port
     ↓
Service
```

**Remember:**

> **IP address identifies the network endpoint; the port identifies the service/application on that endpoint.**


# Week 2 — Point 2: Private IP vs Public IP

### Private IP

A **private IP** is used inside a private network such as a company network, home network, or cloud VNet/VPC.

Private IPv4 ranges:

```
10.0.0.0     – 10.255.255.255
172.16.0.0   – 172.31.255.255
192.168.0.0  – 192.168.255.255
```

Examples:

```
10.10.60.124
172.16.5.20
192.168.1.50
```

Private IPs are **not directly routable over the public Internet**.

---

### Public IP

A **public IP** is used for communication over the public Internet.

Example:

```
203.0.113.10
```

A public IP can be associated with an Internet-facing service, subject to routing and firewall rules.

---

### Production example

```
Internet
    ↓
Public IP / Load Balancer
    ↓
Web Server
10.10.10.10
    ↓
Application Server
10.10.20.10
    ↓
Database Server
10.10.30.10
```

Internal servers can communicate using **private IPs**, while only the required public-facing layer is exposed to the Internet.

---

### NAT

Private servers can access the Internet through **NAT (Network Address Translation)**:

```
Private IP
10.10.10.10
     ↓
    NAT
     ↓
Public IP
     ↓
Internet
```

NAT will be covered in detail later.

---

### Check IPs on Linux

```
ip -br addr
```

Check routing:

```
ip route
```

---

### Important points

```
Private IP
→ Used inside private networks
→ Not directly Internet-routable

Public IP
→ Used for public Internet communication
→ May be reachable from Internet depending on firewall/routing

NAT
→ Allows private systems to communicate externally
```

### Important production rule

> **Private does not automatically mean secure.** Security still depends on firewalls, network segmentation, authentication, and access controls.

### Remember

```
IP address       → Identifies the network endpoint
Private/Public   → Defines addressing/routing scope
Port             → Identifies the service on that endpoint
Firewall         → Controls whether traffic is allowed
```

# Week 2 — Point 3: CIDR

**CIDR** = **Classless Inter-Domain Routing**

CIDR is a notation used to define an **IP network and how much of the IP address represents the network portion**.

### Basic format

```
IP address / prefix length
```

Example:

```
192.168.1.0/24
```

Here:

```
192.168.1.0 → Network address
/24         → 24 bits are used for the network portion
```

### Common CIDR examples

```
10.0.0.0/8
172.16.0.0/16
192.168.1.0/24
```

### What does `/24` mean?

IPv4 has **32 bits**.

```
/24 → 24 network bits
       8 host bits
```

Therefore:

```
2^8 = 256
```

So `192.168.1.0/24` contains **256 IPv4 addresses**.

For a traditional subnet, 2 addresses are normally reserved for the network and broadcast addresses, leaving **254 usable host addresses**.

Example:

```
192.168.1.0   → Network address
192.168.1.1   → Host
192.168.1.2   → Host
...
192.168.1.254 → Host
192.168.1.255 → Broadcast
```

### Common CIDR sizes

|CIDR|Total IPv4 addresses|
|---|---|
|`/8`|16,777,216|
|`/16`|65,536|
|`/24`|256|
|`/25`|128|
|`/26`|64|
|`/27`|32|
|`/28`|16|
|`/30`|4|

For traditional IPv4 subnets, the usable host count is generally **2 fewer** than the total, although there are special cases such as `/31` point-to-point networks.

### Why CIDR is important

CIDR is used in:

- Subnet configuration
- Routing
- Firewall rules
- Cloud networking
- Security groups
- Network access control

Example:

```
10.10.60.0/24
```

means the rule/network covers the address block:

```
10.10.60.0 → 10.10.60.255
```

Instead of writing 256 individual IP addresses, you can represent the whole range with:

```
10.10.60.0/24
```

### Linux example

When you run:

```
ip -br addr
```

you may see:

```
eth0    UP    10.10.60.124/24
```

The `/24` is the **CIDR prefix length**.

### Remember

```
CIDR
 ↓
IP address + prefix length

192.168.1.0/24
       ↓
/24 = 24 network bits
       ↓
8 host bits
       ↓
256 total addresses
```

> **Key point:** CIDR tells you how large an IP network is by specifying how many bits belong to the network portion.

# Week 2 — Point 4: Subnets

### What is a Subnet?

A **subnet is a smaller network created by dividing a larger network into smaller network segments.**

Example:

```
10.10.0.0/16
      ↓
 ┌────┼────┐
 ↓    ↓    ↓
Web  App   DB
/24  /24   /24
```

### Why use subnets?

Subnets help with:

- Network organization
- Security
- Traffic control
- Routing
- Network isolation
- IP address management

### Example

```
10.10.10.0/24 → Web servers
10.10.20.0/24 → Application servers
10.10.30.0/24 → Database servers
```

Example architecture:

```
Internet
   ↓
Web subnet
10.10.10.x
   ↓
Application subnet
10.10.20.x
   ↓
Database subnet
10.10.30.x
```

### Subnet and CIDR

CIDR determines the subnet size.

Example:

```
192.168.1.0/26
```

```
/26 → 26 network bits
      6 host bits

2^6 = 64 total addresses
```

Traditional IPv4 subnet:

```
192.168.1.0   → Network address
192.168.1.1   → Usable host
...
192.168.1.62  → Usable host
192.168.1.63  → Broadcast
```

Normally:

```
64 total
62 usable host addresses
```

### Check subnet on Linux

```
ip addr
```

Example:

```
inet 10.10.60.124/24
```

Check routes:

```
ip route
```

Example:

```
10.10.60.0/24 dev eth0
```

### Important distinction

```
CIDR    → Defines network/subnet size
Subnet  → Network segment
Routing → Provides path between networks
Firewall → Controls whether traffic is allowed
```

**Important:** Different subnets do **not automatically block communication**. Routing and firewall/security rules determine whether traffic can actually pass between them.

> **Key point: A subnet divides a larger network into smaller, manageable network segments.**


# Week 2 — Point 5: Routing

**Routing** is the process of deciding **which path a network packet should take to reach its destination**.

### Routing table

Linux stores routing information in a **routing table**.

View it:

```
ip route
```

Example:

```
10.10.60.0/24 dev eth0
default via 10.10.60.1 dev eth0
```

```
10.10.60.0/24 → Directly connected network
10.10.60.1     → Default gateway
eth0           → Network interface
```

### Default gateway

```
default via 10.10.60.1 dev eth0
```

Means:

> If Linux doesn't have a more specific route, send the packet to `10.10.60.1` through `eth0`.

### Check the route to a specific IP

```
ip route get 8.8.8.8
```

Example:

```
8.8.8.8 via 10.10.60.1 dev eth0 src 10.10.60.124
```

This tells you:

```
Destination → 8.8.8.8
Gateway     → 10.10.60.1
Interface   → eth0
Source IP   → 10.10.60.124
```

### Local vs remote network

If the destination is in the same subnet:

```
10.10.60.124 → 10.10.60.200
```

Linux can communicate directly through the local interface.

If the destination is in another network:

```
10.10.60.124 → 10.10.70.50
```

Linux normally needs a route through a gateway/router.

### Routing vs Firewall

```
Routing → Where should the packet go?
Firewall → Is the traffic allowed?
```

A route can exist while a firewall still blocks the traffic.

### Routing vs DNS

```
DNS     → Converts hostname to IP
Routing → Determines the path to that IP
```

Example:

```
db.example.com
      ↓ DNS
10.10.30.20
      ↓ Routing
Gateway / Interface
      ↓
Database
```

### Useful commands

```
ip -br addr
```

→ Show network interfaces and IPs.

```
ip route
```

→ Show routing table.

```
ip route get <destination-IP>
```

→ Show which route Linux will use.

### Production troubleshooting

```
Application cannot connect
        ↓
Check DNS
        ↓
Check routing
        ↓
Check connectivity
        ↓
Check port
        ↓
Check firewall
        ↓
Check application
```

> **Key point:** Routing determines **where a packet goes**; the routing table tells Linux **which path to use**.


# Week 2 — Point 6: TCP

**TCP (Transmission Control Protocol)** is a transport protocol that provides **reliable, ordered communication** between network endpoints.

### Why TCP?

TCP handles things such as:

- Reliable delivery
- Correct ordering of data
- Retransmission of lost data
- Acknowledgements
- Flow control
- Congestion control

### TCP 3-Way Handshake

Before normal communication, TCP establishes a connection:

```
Client                  Server
  |                       |
  | ------ SYN ---------> |
  | <--- SYN-ACK -------- |
  | ------ ACK ---------> |
  |                       |
  |   Connection ready    |
```

```
SYN     → Request connection
SYN-ACK → Accept + acknowledge
ACK     → Confirm
```

### IP + Port + TCP

```
10.10.30.20:5432
```

```
10.10.30.20 → Destination IP
5432        → Destination port
TCP         → Transport protocol
```

Remember:

```
IP   → Which host?
Port → Which service?
TCP  → Reliable transport between endpoints
```

### Important TCP states

```
LISTEN       → Waiting for connections
SYN-SENT     → Connection request sent
SYN-RECV     → SYN received
ESTABLISHED  → Connection established
TIME-WAIT    → Waiting after connection termination
CLOSE-WAIT   → Waiting for local application to close
```

### Check TCP connections

```
ss -t
```

Show listening TCP ports:

```
ss -lnt
```

Show established TCP connections:

```
ss -tn state established
```

### Production example

Application server:

```
10.10.20.10
```

Database:

```
10.10.30.20:5432
```

Connection path:

```
Application
    ↓
DNS
    ↓
Destination IP
    ↓
Routing
    ↓
Firewall
    ↓
TCP port 5432
    ↓
PostgreSQL
```

If the TCP connection fails, investigate each layer instead of immediately blaming the database.

### TCP vs UDP

```
TCP → Connection-oriented, reliable, ordered
UDP → Connectionless, lower overhead, no TCP-style delivery guarantee
```

### Key point

> **TCP establishes a connection between endpoints and provides reliable, ordered delivery of data.**

For production troubleshooting, remember:

```
IP → Host
Port → Service
TCP → Transport connection
```

# Week 2 — Point 7: UDP

**UDP (User Datagram Protocol)** is a **connectionless transport protocol** used to send data between network endpoints.

### Key characteristics

- Connectionless
- No TCP-style 3-way handshake
- Lower protocol overhead
- Sends data as **datagrams**
- No TCP-style guarantee of reliable delivery
- No TCP-style ordering guarantee
- No TCP-style retransmission mechanism

### TCP vs UDP

|TCP|UDP|
|---|---|
|Connection-oriented|Connectionless|
|3-way handshake|No TCP-style handshake|
|Reliable delivery mechanisms|No TCP-style reliability|
|Ordered byte stream|Individual datagrams|
|Retransmission|No TCP-style retransmission|
|More protocol overhead|Lower protocol overhead|

### UDP uses ports

Example:

```
10.10.20.10:53/UDP
```

```
10.10.20.10 → IP address
53           → Port
UDP          → Transport protocol
```

Remember:

```
IP   → Which host?
Port → Which service?
UDP  → Transport protocol
```

### Common UDP examples

```
DNS  → UDP 53
NTP  → UDP 123
DHCP → UDP 67/68
```

Some protocols can use **both UDP and TCP** depending on the situation. For example, DNS is not UDP-only.

### UDP packet loss

If a UDP datagram is lost:

```
Datagram 1 → ✓
Datagram 2 → ✗
Datagram 3 → ✓
```

UDP itself does not provide TCP-style automatic retransmission.

If reliability is required, the **application or higher-level protocol** must provide it.

### Linux commands

Show UDP sockets:

```
ss -u
```

Show listening UDP sockets:

```
ss -lun
```

Check DNS:

```
dig example.com
```

Inspect network packets:

```
tcpdump
```

### Production troubleshooting

For a UDP-based service:

```
Application
    ↓
Destination IP
    ↓
Routing
    ↓
Firewall
    ↓
UDP port
    ↓
Service
```

For example, if DNS isn't working:

```
DNS configuration
      ↓
DNS server IP
      ↓
Routing
      ↓
Firewall
      ↓
UDP/TCP 53
      ↓
DNS service
```

### Important distinction

> **UDP is not simply "TCP but faster."** UDP is a simpler, connectionless transport protocol that provides fewer delivery guarantees and lets the application decide what reliability, ordering, or recovery it needs.

### Key point

```
TCP → Connection-oriented + reliable/ordered delivery mechanisms
UDP → Connectionless + datagrams + lower overhead
```


# Week 2 — Point 8: Ports

A **port** is a logical number used to identify a **specific network service/application** on a device.

### IP vs Port

```
IP address → Which machine?
Port       → Which service?
```

Example:

```
10.10.30.20:5432
```

```
10.10.30.20 → Server IP
5432        → Port
```

If PostgreSQL is running on port `5432`, an application can connect to:

```
10.10.30.20:5432
```

---

## Port range

TCP and UDP ports range from:

```
0 – 65535
```

Common categories:

```
0–1023       → Well-known ports
1024–49151   → Registered ports
49152–65535  → Dynamic/private ports
```

### Common ports

|Port|Protocol|Common service|
|---|---|---|
|22|TCP|SSH|
|53|TCP/UDP|DNS|
|80|TCP|HTTP|
|443|TCP|HTTPS|
|5432|TCP|PostgreSQL|
|3306|TCP|MySQL|
|3389|TCP|RDP|

A port number by itself does **not** guarantee what application is using it. The actual service configuration determines that.

---

## Listening port

A service that is waiting for incoming connections is **listening** on a port.

Check listening TCP/UDP sockets:

```
ss -lntup
```

Example:

```
LISTEN 0 128 0.0.0.0:22
```

This means a TCP service is listening on port `22`.

---

## Check a specific port

```
ss -lntp | grep ':22'
```

For UDP:

```
ss -lnup | grep ':53'
```

---

## Test connectivity to a port

Use `nc`:

```
nc -vz 10.10.30.20 5432
```

Example successful result:

```
Connection to 10.10.30.20 5432 port [tcp/postgresql] succeeded!
```

This tells you that a TCP connection to that destination port could be established.

It does **not** prove that the application itself is healthy.

---

## Production troubleshooting

Suppose an application cannot connect to PostgreSQL:

```
Application
     ↓
10.10.30.20:5432
     ↓
Routing
     ↓
Firewall
     ↓
Port 5432
     ↓
PostgreSQL
```

Check whether PostgreSQL is listening:

```
ss -lntp | grep ':5432'
```

Test from the application server:

```
nc -vz 10.10.30.20 5432
```

### Important distinction

```
Port listening
      ↓
Does service have a socket?
```

```
Port reachable
      ↓
Can another machine establish network connectivity?
```

```
Application working
      ↓
Is the actual application/service functioning correctly?
```

These are **three different things**.

### Key point

> **An IP address identifies the network endpoint; a port identifies the service endpoint on that host.**

Example:

```
10.10.30.20:5432
     ↓       ↓
    IP      Port
     ↓       ↓
   Host   PostgreSQL
```

# Week 2 — Point 9: DNS

### What is DNS?

**DNS = Domain Name System**

DNS converts a **hostname/domain name into an IP address**.

```
db.company.com
      ↓
     DNS
      ↓
10.10.30.20
```

### Why DNS?

Instead of remembering IP addresses:

```
10.10.30.20
```

we can use:

```
db.company.com
```

If the server IP changes, we can update the DNS record instead of changing every application configuration.

---

### Common DNS Records

```
A      → IPv4 address
AAAA   → IPv6 address
CNAME  → Alias to another hostname
MX     → Mail server
```

Example:

```
db.company.com → 10.10.30.20
```

This is an **A record**.

---

### Useful Linux Commands

Check DNS:

```
dig example.com
```

Get only the IP:

```
dig +short example.com
```

Alternative:

```
nslookup example.com
```

Check system DNS configuration:

```
resolvectl status
```

---

### DNS vs Routing

```
DNS
→ What is the IP?

Routing
→ How do I reach that IP?
```

Example:

```
db.company.com
      ↓
DNS
      ↓
10.10.30.20
      ↓
Routing
      ↓
Network path
```

### Production Troubleshooting

If an application cannot connect to a database:

```
Hostname
   ↓
DNS
   ↓
IP address
   ↓
Routing
   ↓
Firewall
   ↓
Port
   ↓
Service
```

### Important Points

- DNS is **not routing**.
- DNS working does **not** mean the server is reachable.
- DNS can use caching and TTL.
- DNS can resolve both public and private names.
- DNS commonly uses UDP, but TCP can also be used.

> **Key point:** DNS converts names into IP addresses so applications can find the correct network endpoint.


# Week 2 — Point 10: HTTP

### What is HTTP?

**HTTP = HyperText Transfer Protocol**

HTTP is a protocol used for communication between a **client and a server**.

```
Client
  ↓ HTTP Request
Server
  ↓ HTTP Response
Client
```

### Example

When you open:

```
http://example.com
```

your browser sends an HTTP request to the server.

The server sends back an HTTP response.

---

### Common HTTP Methods

```
GET     → Get/read data
POST    → Create/send data
PUT     → Update data
DELETE  → Delete data
```

Example:

```
GET /users
```

means:

> Give me the users.

---

### HTTP Status Codes

```
2xx → Success
3xx → Redirection
4xx → Client error
5xx → Server error
```

Important examples:

```
200 → OK
301 → Permanent redirect
302 → Temporary redirect
400 → Bad Request
401 → Unauthorized
403 → Forbidden
404 → Not Found
500 → Internal Server Error
502 → Bad Gateway
503 → Service Unavailable
```

---

### HTTP Request Example

```
GET /api/users HTTP/1.1
Host: example.com
```

Server response:

```
HTTP/1.1 200 OK
```

followed by the response data.

---

### Test HTTP from Linux

```
curl http://example.com
```

Show response headers:

```
curl -I http://example.com
```

Verbose troubleshooting:

```
curl -v http://example.com
```

---

### HTTP vs HTTPS

```
HTTP
→ Communication is not protected by TLS

HTTPS
→ HTTP + TLS encryption
```

We'll cover **HTTPS and TLS separately** in the next points.

### Key point

> **HTTP is the protocol used for request-and-response communication between clients and web servers.**


# Week 2 — Point 11: HTTPS

### What is HTTPS?

**HTTPS = HTTP Secure**

HTTPS is **HTTP communication protected using TLS**.

```
Client
   ↓
HTTPS Request
   ↓
Web Server
   ↓
HTTPS Response
```

### Why HTTPS?

HTTPS provides:

- **Encryption** → Protects data from being read in transit
- **Authentication** → Certificate helps verify the server
- **Integrity** → Helps detect modification of data in transit

### HTTPS Port

HTTPS commonly uses:

```
443/TCP
```

HTTP commonly uses:

```
80/TCP
```

### HTTP vs HTTPS

```
HTTP
→ Not protected by TLS
→ Commonly port 80

HTTPS
→ HTTP + TLS
→ Encrypted/protected communication
→ Commonly port 443
```

### Example

```
https://example.com
```

The client establishes a secure TLS connection with the server and then sends HTTP requests through that protected connection.

### Test HTTPS from Linux

```
curl https://example.com
```

Check connection details:

```
curl -v https://example.com
```

Check headers:

```
curl -I https://example.com
```

### Important distinction

```
HTTP  → Application protocol
TLS   → Security/cryptographic protocol
HTTPS → HTTP carried over TLS
```

> **Key point:** HTTPS protects HTTP communication using TLS, commonly over TCP port `443`.


# Week 2 — Point 12: TLS

### What is TLS?

**TLS = Transport Layer Security**

TLS is a security protocol that protects data while it travels between a client and server.

```
Client
   ↓
   TLS
   ↓
Server
```

### Why do we need TLS?

TLS provides three important protections:

```
Encryption
→ Others cannot easily read the data in transit

Authentication
→ Helps verify that you are communicating with the intended server

Integrity
→ Helps detect if data was modified during transmission
```

### HTTPS and TLS

HTTPS is:

```
HTTP + TLS
```

Example:

```
https://example.com
```

The basic flow is:

```
Client
   ↓
TLS connection
   ↓
Secure connection established
   ↓
HTTP request/response
```

So remember:

```
HTTP → Application protocol
TLS  → Security protocol
HTTPS → HTTP protected by TLS
```

### TLS Certificate

A website/server presents a **TLS certificate** during the TLS connection.

The certificate contains information such as:

```
Server/domain identity
Public key
Certificate validity
Certificate issuer
```

The client uses the certificate as part of verifying the server's identity.

### HTTPS Port

HTTPS commonly uses:

```
443/TCP
```

Example:

```
10.10.30.20:443
```

### Test TLS with Linux

```
curl -v https://example.com
```

This can show TLS connection details during the request.

You can also check only the HTTP headers:

```
curl -I https://example.com
```

### Simple production example

```
User
  ↓
HTTPS
  ↓
TLS encryption
  ↓
Load Balancer / Web Server
  ↓
Application
```

Without TLS:

```
Client ───── HTTP ───── Server
```

With TLS:

```
Client ═════ TLS ═════ Server
             ↑
       Protected data
```

### Important distinction

TLS protects the **communication in transit**. It does not automatically make the application, server, database, or endpoint secure.

For example:

```
TLS enabled
     ↓
Data protected in transit
```

But you still need:

```
Authentication
Authorization
Firewall
Secure application
Server security
```

### Key points to remember

```
TLS
→ Protects communication between endpoints

Encryption
→ Protects confidentiality

Authentication
→ Helps verify the server

Integrity
→ Helps detect modification

HTTPS
→ HTTP + TLS

HTTPS port
→ 443/TCP
```

> **Key point:** TLS provides the security layer that protects data exchanged between a client and server. HTTPS is HTTP running over TLS.


# Week 2 — Point 13: SSH

### What is SSH?

**SSH = Secure Shell**

SSH is used to **securely connect to and manage a remote server**.

```
Your PC
   ↓ SSH
Linux Server
```

### Default SSH Port

```
22/TCP
```

Example:

```
10.10.60.124:22
```

```
10.10.60.124 → Server IP
22            → SSH port
TCP           → Transport protocol
```

### Basic SSH Command

```
ssh username@server-ip
```

Example:

```
ssh root@10.10.60.124
```

### SSH Authentication

Two common methods:

**Password:**

```
Username + Password
```

**SSH key:**

```
Private key → Keep secret
Public key  → Stored on server
```

Never share your private key.

### SSH Configuration

SSH server configuration:

```
/etc/ssh/sshd_config
```

Validate configuration before applying changes:

```
sudo sshd -t
```

Check SSH service:

```
systemctl status ssh
```

### Check SSH Listening Port

```
ss -lntp | grep ':22'
```

Example:

```
LISTEN ... 0.0.0.0:22
```

This means an SSH service is listening on TCP port 22.

### SSH Logs

View recent SSH logs:

```
journalctl -u ssh -n 20
```

Follow logs in real time:

```
journalctl -u ssh -f
```

These logs can show:

- Successful logins
- Failed authentication
- Source IP address
- Session creation

### SSH Troubleshooting

If SSH connection fails:

```
Cannot SSH
    ↓
Check network connectivity
    ↓
Check routing
    ↓
Check TCP port 22
    ↓
Check SSH service
    ↓
Check SSH listening port
    ↓
Check authentication
    ↓
Check SSH logs
```

Test port 22:

```
nc -vz <server-ip> 22
```

### Important Commands

```
ssh user@server-ip
systemctl status ssh
ss -lntp | grep ':22'
journalctl -u ssh -n 20
journalctl -u ssh -f
sudo sshd -t
nc -vz <server-ip> 22
```

### Security Basics

For production:

- Prefer SSH keys where appropriate.
- Protect private keys.
- Restrict SSH access using firewall/security rules.
- Avoid unnecessary direct `root` access.
- Monitor SSH authentication logs.
- Always validate SSH configuration before applying changes.

**Changing port 22 to another port is not a substitute for proper security controls.**

### Key Point

> **SSH provides secure remote access to Linux servers, normally using TCP port 22.**

```
SSH
 ↓
Secure remote access
 ↓
TCP
 ↓
Port 22
 ↓
Authentication
 ↓
Remote shell
```


# Week 2 — Point 14: NAT

### What is NAT?

**NAT = Network Address Translation**

NAT changes IP addresses, and sometimes port numbers, when traffic moves between networks.

```
Private IP
    ↓
   NAT
    ↓
Public IP
    ↓
Internet
```

### Why NAT?

Private IP addresses are commonly used inside internal networks:

```
10.0.0.0/8
172.16.0.0/12
192.168.0.0/16
```

NAT allows private systems to communicate with external networks.

---

### SNAT

**SNAT = Source NAT**

Changes the **source IP**.

```
10.10.10.20
     ↓
   SNAT
     ↓
Public IP
     ↓
Internet
```

Mainly used for **outbound traffic**.

---

### DNAT

**DNAT = Destination NAT**

Changes the **destination IP**.

```
Internet
   ↓
Public IP:443
   ↓
 DNAT
   ↓
10.10.10.20:443
```

Commonly used for **inbound traffic / port forwarding**.

---

### PAT / NAPT

NAT can also translate **ports**.

Example:

```
192.168.1.10:50000
        ↓
Public-IP:40001
```

This allows multiple internal devices to share a public IP.

---

### NAT vs Routing vs Firewall

```
Routing
→ Where should the packet go?

NAT
→ What IP/port should be translated?

Firewall
→ Is the traffic allowed?
```

Remember:

```
NAT ≠ Firewall
```

NAT itself should **not** be considered a security mechanism.

---

### Production example

```
Private Server
10.10.20.10
      ↓
   Routing
      ↓
   Firewall
      ↓
    NAT
      ↓
   Internet
```

For an inbound application:

```
Internet
   ↓
Public-IP:443
   ↓
Firewall
   ↓
DNAT
   ↓
10.10.20.10:443
```

### Useful Linux command

On systems using nftables:

```
sudo nft list ruleset
```

On environments using iptables:

```
sudo iptables -t nat -L -n -v
```

### Key points

```
NAT  → Network Address Translation
SNAT → Changes source address
DNAT → Changes destination address
PAT  → Translates address + port
```

> **Key point:** NAT translates IP addresses (and commonly ports) so systems can communicate across network boundaries.

# Week 2 — Point 15: Firewall

### What is a Firewall?

A **firewall controls network traffic** by allowing or blocking connections based on defined rules.

```
Incoming Traffic
       ↓
   Firewall
       ↓
 ALLOW / BLOCK
```

### Why use a Firewall?

A firewall helps:

- Protect servers from unwanted connections
- Control access to ports
- Restrict who can connect to services
- Control inbound and outbound traffic

---

### Inbound vs Outbound

**Inbound:**

```
Client → Server
```

Example:

```
Internet → Server:443
```

**Outbound:**

```
Server → Internet
```

Example:

```
Server → External API:443
```

---

### Firewall Rule Example

Allow SSH:

```
TCP 22 → ALLOW
```

Allow HTTPS:

```
TCP 443 → ALLOW
```

Block PostgreSQL from unauthorized networks:

```
TCP 5432 → BLOCK
```

In production, PostgreSQL should generally be accessible **only from trusted application/database-management networks**, not openly from the Internet.

---

### Common Linux Firewall Tools

Ubuntu commonly provides **UFW** as a simpler firewall management interface:

```
sudo ufw status
```

Show numbered rules:

```
sudo ufw status numbered
```

Modern Linux also uses **nftables**:

```
sudo nft list ruleset
```

You may also encounter legacy `iptables`:

```
sudo iptables -L -n -v
```

---

### Firewall vs NAT vs Routing

```
Routing
→ Where should the packet go?

NAT
→ Should the IP/port be translated?

Firewall
→ Is the traffic allowed or blocked?
```

---

### Production Example

```
Internet
   ↓
Firewall
   ↓
Allow TCP 443
   ↓
Web Server
```

For a database:

```
Application Server
       ↓
   TCP 5432
       ↓
    Firewall
       ↓
   PostgreSQL
```

The firewall should allow only the required source and destination.

---

### Troubleshooting

If an application cannot connect:

```
Application
    ↓
DNS
    ↓
Routing
    ↓
Firewall
    ↓
Port
    ↓
Service
```

Check whether the service is listening:

```
ss -lntp
```

Check firewall rules:

```
sudo ufw status
```

or:

```
sudo nft list ruleset
```

### Important distinction

```
Connection refused
→ Host was reached, but connection was rejected/not accepted.

Connection timed out
→ Traffic may be blocked, dropped, or there may be a network/path problem.
```

Don't automatically conclude that a timeout means "firewall"; routing and other network problems can cause it too.

### Key Point

> **A firewall controls which network traffic is allowed or blocked according to security rules.**

```
Traffic
   ↓
Firewall
   ↓
ALLOW / DROP / REJECT
```


# Week 2 — Point 16: Reverse Proxy

### What is a Reverse Proxy?

A **reverse proxy** is a server that receives client requests and forwards them to a backend application.

```
Client
   ↓
Reverse Proxy
   ↓
Backend Application
```

### Example

```
User
 ↓
https://app.company.com
 ↓
Nginx :443
 ↓
Application :3000
```

The user connects to Nginx, and Nginx forwards the request to the application.

### Why use a Reverse Proxy?

- Hide backend details
- Provide a single entry point
- Route requests to different applications
- Handle HTTPS/TLS
- Provide logging
- Load balance multiple backend servers

### Nginx Example

```
server {
    listen 80;
    server_name app.company.com;

    location / {
        proxy_pass http://127.0.0.1:3000;
    }
}
```

Meaning:

```
Client
  ↓
Nginx :80
  ↓
127.0.0.1:3000
  ↓
Application
```

### Common Production Setup

```
Internet
   ↓
DNS
   ↓
Firewall
   ↓
Nginx
   ↓
Backend Application
```

HTTPS can be handled by Nginx:

```
Client
   ↓ HTTPS :443
Nginx
   ↓ HTTP :3000
Backend
```

This is called **TLS termination**.

### 502 Bad Gateway

If Nginx is working but the backend is unavailable, you may see:

```
502 Bad Gateway
```

Check:

```
systemctl status nginx
```

```
nginx -t
```

```
ss -lntp | grep ':3000'
```

```
curl http://127.0.0.1:3000
```

### Reverse Proxy vs Load Balancer

```
Reverse Proxy
→ Receives and forwards requests

Load Balancer
→ Distributes requests across multiple backends
```

A reverse proxy such as Nginx can also perform load balancing.

### Key Point

> **A reverse proxy sits between clients and backend servers and forwards client requests to the appropriate backend.**

```
Client
  ↓
Reverse Proxy
  ↓
Backend
```


# Week 2 — Point 17: Load Balancing

### What is Load Balancing?

**Load balancing** distributes incoming traffic across multiple backend servers.

```
Client
   ↓
Load Balancer
   ↓
┌────────┬────────┬────────┐
↓        ↓        ↓
App 1    App 2    App 3
```

### Why use Load Balancing?

- Distribute traffic
- Prevent one server from becoming overloaded
- Improve availability
- Support more users
- Make it easier to handle server failures

### Example

```
App Server 1 → 10.10.20.11
App Server 2 → 10.10.20.12
App Server 3 → 10.10.20.13
```

The load balancer distributes requests:

```
Request 1 → App 1
Request 2 → App 2
Request 3 → App 3
Request 4 → App 1
```

### Health Checks

The load balancer checks backend servers:

```
App 1 → Healthy ✓
App 2 → Healthy ✓
App 3 → Down ✗
```

Traffic is then sent only to healthy servers.

### Common Algorithms

**Round Robin**

```
App 1 → App 2 → App 3 → App 1
```

**Least Connections**

Sends a new request to the server with fewer active connections.

### Reverse Proxy vs Load Balancer

```
Reverse Proxy
→ Receives requests and forwards them to backend servers

Load Balancer
→ Distributes requests across multiple backend servers
```

A reverse proxy such as **Nginx** can also perform load balancing.

### Production Example

```
Internet
   ↓
DNS
   ↓
Load Balancer
   ↓
┌─────────────┬─────────────┐
↓             ↓
App Server 1  App Server 2
```

If one server fails:

```
App Server 1 ✗
      ↓
Load Balancer
      ↓
App Server 2 ✓
```

Users can continue accessing the application.

### Key Point

> **Load balancing distributes traffic across multiple backend servers to improve availability, scalability, and reliability.**


# Week 2 — Network Commands: Remaining 4

These are the **remaining commands** we need to cover. `ping` is the one you should know well; the other three only need practical basic knowledge for now.

---

## 1. `ping` ⭐⭐⭐⭐⭐

### What is `ping`?

`ping` is used to check **basic network connectivity** between your machine and another host.

It uses **ICMP** packets.

```
ping 8.8.8.8
```

Example:

```
64 bytes from 8.8.8.8: icmp_seq=1 ttl=117 time=20 ms
```

This tells you that your machine received a response.

### What can you check?

```
ping
 ↓
Reachability
Packet loss
Latency
```

Check a limited number of packets:

```
ping -c 4 8.8.8.8
```

Check a hostname:

```
ping google.com
```

### Important limitation

A failed ping does **not always mean the server is down**.

ICMP may be blocked by a firewall.

```
ping fails
   ↓
Could be:
- Host down
- Network problem
- Routing problem
- Firewall blocking ICMP
```

So don't use `ping` as the only connectivity test.

---

# 2. `wget` ⭐⭐⭐

### What is `wget`?

`wget` is mainly used to **download files or retrieve content from HTTP/HTTPS URLs**.

Example:

```
wget https://example.com/file.zip
```

Download with a different filename:

```
wget -O myfile.zip https://example.com/file.zip
```

### Production uses

```
wget
 ↓
Download packages/files
Download artifacts
Retrieve files from HTTP/HTTPS
Basic URL testing
```

Example:

```
wget https://server.company.com/releases/app.tar.gz
```

### Remember

> **`wget` = Download/retrieve content from a URL.**

You don't need to learn all of its options now.

---

# 3. `traceroute` ⭐⭐⭐

### What is `traceroute`?

`traceroute` shows the **network hops between your machine and a destination**.

```
traceroute 8.8.8.8
```

Conceptually:

```
Your Server
    ↓
Hop 1 → Router
    ↓
Hop 2 → Router
    ↓
Hop 3 → Router
    ↓
Destination
```

A **hop** is a network device/router encountered along the path.

### Why use it?

Useful when you suspect a **routing or network-path problem**.

Example:

```
Server
  ↓
Router 1 ✓
  ↓
Router 2 ✓
  ↓
Router 3 ✗
  ↓
Destination
```

This can help identify where along the path the problem may be occurring.

### Important limitation

A `* * *` response does **not automatically mean that hop is broken**. Some routers intentionally don't respond to traceroute probes.

### Remember

> **`traceroute` = Show the network path/hops to a destination.**

---

# 4. `tcpdump` ⭐⭐⭐⭐

### What is `tcpdump`?

`tcpdump` is a **packet capture and network troubleshooting tool**.

It lets you see network packets entering and leaving an interface.

Basic:

```
sudo tcpdump
```

Specify an interface:

```
sudo tcpdump -i eth0
```

Capture HTTPS traffic:

```
sudo tcpdump -i eth0 port 443
```

Capture PostgreSQL traffic:

```
sudo tcpdump -i eth0 port 5432
```

Capture traffic from a specific host:

```
sudo tcpdump -i eth0 host 10.10.30.20
```

Stop capture:

```
Ctrl + C
```

### Production example

Application cannot connect to PostgreSQL:

```
Application
     ↓
TCP 5432
     ↓
Database
```

Run:

```
sudo tcpdump -i eth0 port 5432
```

You can investigate whether packets are actually appearing on the interface.

This helps distinguish problems such as:

```
No packets
    ↓
Possible routing/firewall/path problem

Packets arriving
    ↓
Investigate service/firewall/application response
```

Don't jump to conclusions from a capture alone—you need to interpret both directions and the TCP flags.

### Remember

> **`tcpdump` = Capture and inspect network packets.**

---

# Quick Revision

|Command|Main purpose|Priority|
|---|---|---|
|`ping`|Check basic connectivity, packet loss, latency|⭐⭐⭐⭐⭐|
|`wget`|Download/retrieve files from URLs|⭐⭐⭐|
|`traceroute`|See network path/hops|⭐⭐⭐|
|`tcpdump`|Capture and inspect packets|⭐⭐⭐⭐|

### Simple troubleshooting flow

```
ping
 ↓
Can I get basic ICMP response?

traceroute
 ↓
What path does traffic take?

wget / curl
 ↓
Can I access the HTTP/HTTPS endpoint?

tcpdump
 ↓
What packets are actually going over the network?
```

### Commands to remember

```
ping -c 4 8.8.8.8

wget https://example.com/file.zip

traceroute 8.8.8.8

sudo tcpdump -i eth0

sudo tcpdump -i eth0 port 443
```

**Most important:** `ping` is your daily basic connectivity tool. `traceroute` helps with path problems, `wget` handles URL/file retrieval, and `tcpdump` is the deeper packet-level troubleshooting tool.