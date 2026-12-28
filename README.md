# The Enclave — Society Chat
**CSC-203L Computer Networks Lab — UET Lahore**  
**Group:** Javeria Naeem (2025-DS-240), Rida Nadeem (2025-DS-202)

- **Scenario:** The Enclave Housing Society
- **Block / AS:** `10.40.0.0/16` · `AS 65040` (ISP: `AS 100`)
- **Protocol / Language:** TCP · Python 3 

## How to Run
1. **Server (laptop):** `python server.py` → listens on the configured port (see `PORT` in `server.py`)
2. **Client (2nd terminal or Android Pydroid 3):** `python client.py`
3. Enter the **server's local Wi-Fi IP**, **Role**, and **Username**.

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
- `server.py` — multi-client TCP server
- `client.py` — chat client (role/username validation, 3 attempts, failure handling)
- `screenshots/` — test and Wireshark screenshots
- `captures/` — Wireshark capture file
- `measurements/` — ping and iperf3 results

## Tests Done
- **Failure handling:** `/quit`, abrupt disconnect, server-off, empty message, duplicate username (`409`), wrong role/username (3 attempts), private to offline user (`404`)
- **Wireshark:** 3-way handshake, `CHAT|...` data bytes, FIN/ACK closing
- **Measurements:** `ping -n 50` and `iperf3` (TCP/UDP) on home Wi-Fi vs phone hotspot

## Part 1 Link (Deployment Note)
In Packet Tracer, the application server is placed in the Server VLAN at `10.40.1.19`.  
Path from Extension Block: `Ext-PC → Branch-SW → R-Branch → R-Core → R-HQ → HQ-SW2 → Server VLAN → Enclave-Chat-Server`.  
External ISP clients would require NAT/public addressing/firewall rules to reach the private network.
