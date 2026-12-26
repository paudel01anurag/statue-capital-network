# BUILD-04: Internet edge and NAT (Phase 5)

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer 9.0.1. Every approval in this record is simulated by the author.

| | |
|---|---|
| Record ID | BUILD-04 |
| Date | 26 December 2026 |
| Devices | `rtr-01`, plus `isp-rtr` and `web-test` to stand in for the internet |
| Status | Done |

## The simulated internet

The lab uses addresses reserved for documentation (RFC 5737), which belong to no one.

| Network | Use |
|---|---|
| 203.0.113.0/30 | The link to the ISP: `isp-rtr` .1, `rtr-01` .2. 203.0.113.2 is the company's one public address |
| 198.51.100.0/24 | "The internet": `isp-rtr` .1, the web server `web-test` .10 |

Like a real provider, `isp-rtr` has no route to the company's private range, 172.20.0.0/24.

![Lab topology](../assets/lab-topology.png)

## What was configured

1. `rtr-01` Gi0/1 to the ISP, 203.0.113.2/30, and a default route to 203.0.113.1.
2. NAT with port translation (PAT): every subinterface marked `ip nat inside`, Gi0/1
   `ip nat outside`, and a standard list `NAT-INSIDE` selecting 172.20.0.0/24 for
   translation to Gi0/1's address with `overload`.

The access rules are checked before translation, so NAT opens nothing the rules block.

## Checks

| # | From | Test | Expected | Result | Evidence |
|---|---|---|---|---|---|
| 1 | `rtr-01` | `show ip interface brief`, `show ip route` | Gi0/1 up/up; default route to the ISP | Pass: "Gateway of last resort is 203.0.113.1" | [interfaces](../evidence/2026-12-26-p5-rtr-01-interfaces.png), [routes](../evidence/2026-12-26-p5-rtr-01-routes.png) |
| 2 | `ws-finance` | Ping `web-test` before NAT | Fails: the reply is addressed to a private address the ISP cannot route | Pass: time-out, not "unreachable", so `ACL-FINANCE` was not the cause | [screenshot](../evidence/2026-12-26-p5-before-nat-ping-web-test.png) |
| 3 | `ws-finance` | Ping `web-test` after NAT | Replies | Pass. TTL 126: two routers in the path | [screenshot](../evidence/2026-12-26-p5-n1-ws-finance-ping-web-test.png) |
| 4 | `ws-finance` | Web page on `web-test` | Loads | Pass | [screenshot](../evidence/2026-12-26-p5-n2-ws-finance-web-test-page.png) |
| 5 | `rtr-01` | `show ip nat translations` | The private address mapped to 203.0.113.2 | Pass: `tcp 203.0.113.2:1026` ↔ `172.20.0.195:1026` to `198.51.100.10:80` | [screenshot](../evidence/2026-12-26-p5-n3-nat-translations.png) |
| 6 | `guest-test` | Web page on `web-test` | Loads: guests get the internet only | Pass | [screenshot](../evidence/2026-12-26-p5-n4-guest-test-web-test-page.png) |
| 7 | `cam-test` | Ping `web-test` | Refused: cameras get no internet (rule 8) | Pass: unreachable from its gateway | [screenshot](../evidence/2026-12-26-p5-n5-cam-test-no-internet.png) |

Configuration screenshots: [isp-rtr](../evidence/2026-12-26-p5-isp-rtr-config.png),
[NAT on rtr-01](../evidence/2026-12-26-p5-nat-config.png). Saved configurations:
[`rtr-01`](../configs/rtr-01.txt), [`isp-rtr`](../configs/isp-rtr.txt).
