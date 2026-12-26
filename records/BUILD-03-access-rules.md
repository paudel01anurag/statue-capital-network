# BUILD-03: Access rules (Phase 4)

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer 9.0.1. Every approval in this record is simulated by the author.

| | |
|---|---|
| Record ID | BUILD-03 |
| Date | 26 December 2026 |
| Device | `rtr-01` |
| Design | [Access rules, version 2](../design/access-rules.md) |
| Status | Done |

## What was configured

Six named extended access lists on `rtr-01`, each applied inbound on one VLAN's
subinterface, so traffic is checked where it enters the router.

| List | On | What it allows, top to bottom |
|---|---|---|
| `ACL-FINANCE` | Gi0/0.10 | DHCP; `dc-01` services (DNS 53, Kerberos 88, LDAP 389, SMB 445, time 123); `fin-01` web and ping; replies to IT management; everything to `scan-01`. Then denies the rest of 172.20.0.0/24 and allows the internet |
| `ACL-CS` | Gi0/0.20 | The same, for 172.20.0.208/28 |
| `ACL-WAREHOUSE` | Gi0/0.40 | The same, for 172.20.0.96/27 |
| `ACL-OFFICE` | Gi0/0.30 | The same, except `fin-01`: only the CEO laptop (172.20.0.67) may reach it |
| `ACL-SECURITY` | Gi0/0.50 | Only replies to IT management and traffic to `scan-01`. Everything else, the internet included, is denied |
| `ACL-GUEST` | Gi0/0.99 | DHCP to `rtr-01`. Denies everything inside, allows the internet. No exception for the scanner: guest devices are visitors' own and outside the scan scope |

The IT management and Servers VLANs have no list. IT management is the admin zone; it is to
be protected on the devices themselves (see "Known gaps").

`fin-01`'s finance application cannot run in Packet Tracer, so its web service stands in
for it. Rule 1 (cloud web servers to `fin-01` on TCP 3306) is design only, because the
site-to-site VPN is not built.

## Checks

Each rule was tested before the lists were applied, when everything could reach everything,
and again after.

| # | From | Test | Rule | Before | After | Evidence |
|---|---|---|---|---|---|---|
| 1 | `ws-office` | Web page on `fin-01` | 7, block | Loads | **Blocked** | [before](../evidence/2026-12-26-p4-before-ws-office-web-fin-01.png), [after](../evidence/2026-12-26-p4-f1-ws-office-web-fin-01-blocked.png) |
| 2 | `ws-finance` | Ping `ws-office` | 11, block | Replies | **Unreachable**, from its gateway | [before and after](../evidence/2026-12-26-p4-ws-finance-before-after-ping-office.png) |
| 3 | `cam-test` | Ping `fin-01` | 8, block | Replies | **Unreachable** | [before and after](../evidence/2026-12-26-p4-f4-cam-test-ping-fin-01.png) |
| 4 | `guest-test` | Ping `dc-01` | 9, block | Replies | **Unreachable** | [before and after](../evidence/2026-12-26-p4-f6-guest-test-ping-dc-01.png) |
| 5 | `ws-finance` | Web page on `fin-01` | 4, allow | | Loads | [screenshot](../evidence/2026-12-26-p4-a1-ws-finance-web-fin-01.png) |
| 6 | `ws-finance` | Ping `fin-01` by name; ping `dc-01` | 6 allow; 11 block | | Name resolves and `fin-01` replies; `dc-01` unreachable (only its service ports are open) | [screenshot](../evidence/2026-12-26-p4-a2-a4-ws-finance-pings.png) |
| 7 | `ws-finance` | Ask for an address again | DHCP line | | Pass: 172.20.0.195 | [screenshot](../evidence/2026-12-26-p4-a5-ws-finance-dhcp-through-acl.png) |
| 8 | `adm-01` | Ping `ws-finance` | 3, allow with replies | | Replies | [screenshot](../evidence/2026-12-26-p4-a6-adm-01-ping-ws-finance.png) |
| 9 | `ws-office` | Ping `ws-finance` | 11 | | **Times out**: the request gets through, the reply is dropped by `ACL-FINANCE` | [screenshot](../evidence/2026-12-26-p4-a7-ws-office-ping-ws-finance.png) |
| 10 | `ceo-laptop` | Web page on `fin-01` | 5, allow | | Loads | [screenshot](../evidence/2026-12-26-p4-f2-ceo-laptop-web-fin-01.png) |
| 11 | `ws-wh` | Web page on `fin-01` | 4, allow | | Loads | [screenshot](../evidence/2026-12-26-p4-f3-ws-wh-web-fin-01.png) |
| 12 | `scan-01` | Ping `cam-test` | 2, allow with replies | Replies | Replies | [before](../evidence/2026-12-26-p4-before-scan-01-pings.png), [after](../evidence/2026-12-26-p4-f5-scan-01-ping-cam-test.png) |
| 13 | `guest-test` | Ask for an address again | Guest DHCP line | | Pass: 172.20.0.2 | [screenshot](../evidence/2026-12-26-p4-f7-guest-test-dhcp.png) |
| 14 | `ws-office` | Ping `fin-01` by name | 6 allow; 7 block | | The name resolves, the ping is refused by the gateway | [screenshot](../evidence/2026-12-26-p4-f8-ws-office-ping-fin-01-by-name.png) |

Configuration screenshots: [ACL-FINANCE](../evidence/2026-12-26-p4-acl-finance-config.png),
[ACL-CS and ACL-WAREHOUSE](../evidence/2026-12-26-p4-acl-cs-warehouse-config.png),
[ACL-OFFICE, ACL-SECURITY and ACL-GUEST](../evidence/2026-12-26-p4-acl-office-security-guest-config.png).

## What the tests showed

- **A blocked packet and a lost reply look different.** When a list drops a device's own
  packet, its gateway answers "destination host unreachable" (tests 2, 3, 4). When a list
  drops the reply, the sender only sees a time-out (test 9).
- **Router access lists do not remember conversations.** Test 9 failed on the way back, and
  tests 8 and 12 only pass because each list lets replies go to the IT management VLAN.
- **One test was repeated.** The first runs of tests 8 and 9 pinged 172.20.0.194, which
  `ws-finance` no longer held after test 7. Both timed out because nothing answered at that
  address. They were repeated against .195.

## Known gaps

- No list on the Servers VLAN: servers can start connections to any VLAN and to the internet.
- The IT management VLAN is not yet protected on the devices: no passwords, no SSH, and no
  limit to `adm-01` on the router and switch management lines.
- Spare switch ports are still enabled and in VLAN 1; the trunks use VLAN 1 as the native VLAN.
