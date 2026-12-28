# The Enclave — Society Chat
**CSC-203L Computer Networks Lab — UET Lahore**  
**Javeria Naeem (2025-DS-240)** · **Rida Nadeem (2025-DS-202)**

- **Scenario:** Gulberg Enclave Housing Society
- **Block / AS / Port:** `10.40.0.0/16` · `AS 65040` (ISP: `AS 100`) · Port `8080` *(guideline port 5040 was blocked by Windows reserved dynamic range 49152–65535)*
- **Protocol / Language:** TCP · Python 3 (`socket` module only)

## How to Run
1. **Server (laptop):** `python server.py` → listens on port `8080`
2. **Client (2nd terminal / Android Pydroid 3):** `python client.py`
3. Enter **Server IP** (laptop Wi-Fi IPv4, e.g., `192.168.x.x`), **Role**, and **Username**:

| Role | Username Prefix | Example |
|---|---|---|
| `GUARD` | `Gate` | `Gate1` |
| `MAINT` | `Maint` | `Maint1` |
| `OFFICE` | `Office` | `Office1` |
| `RESIDENT` | `Res` | `Res1` |

*(3 attempts allowed on wrong role/username. Commands: `/users`, `/msg <user> <text>`, `/quit`)*

## Protocol (A4)
| Message | Format | Action |
|---|---|---|
| `JOIN` | `JOIN\|role\|username` | Register & broadcast join |
| `CHAT` | `CHAT\|username\|text` | Broadcast to all others |
| `PRIV` | `PRIV\|from\|to\|text` | Send only to target user |
| `USERS` | `USERS\|list` | Return online users |
| `LEAVE` | `LEAVE\|username` | Remove & broadcast leave |
| `ERROR` | `ERROR\|code\|text` | Display error, stay alive |

**Why TCP:** Alerts must not be lost or reordered; TCP guarantees reliable, ordered delivery.

## Files
- `server.py` — multi-client TCP server (port 8080)
- `client.py` — chat client (role/username validation, 3 attempts, failure handling)
- `screenshots/` — test + Wireshark screenshots
- `captures/enclave_chat.pcapng` — Wireshark capture (`tcp.port == 8080`)
- `measurements/` — ping + iperf3 results

## Tests Done
- **Failure handling:** `/quit`, abrupt disconnect, server-off, empty message, duplicate username (`409`), wrong role/username (3 attempts), private to offline user (`404`)
- **Wireshark:** 3-way handshake, `CHAT|...` bytes, FIN/ACK closing
- **Measurements:** `ping -n 50` + `iperf3` (TCP/UDP) on home Wi-Fi vs phone hotspot

## Part 1 Link (Deployment Note)
In Packet Tracer, the app server sits at **`Enclave-Chat-Server` = `10.40.1.19`** in **VLAN 50 (Servers)**.  
Path from Extension Block: `Ext-PC → Branch-SW → R-Branch → R-Core → R-HQ → HQ-SW2 → VLAN 50 → Enclave-Chat-Server`.  
If clients were outside on the ISP side, private `10.40.x.x` would require NAT/public IP/firewall rules.
