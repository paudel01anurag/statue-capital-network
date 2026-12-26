# Access rules

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer.

| | |
|---|---|
| Written | 25 December 2026 |
| Status | Planned. Not yet configured or tested (Phase 4) |

VLANs separate traffic; access rules decide what may cross between them. Routing between
VLANs allows everything by default, so these rules live on `rtr-01`, where every packet
between VLANs passes. Rules are read top to bottom and the first match wins. Traffic
inside one VLAN never reaches the router, so these rules do not apply to it.

| # | From | To | Decision |
|---|---|---|---|
| 1 | Cloud web servers, over the site-to-site VPN | `fin-01`, TCP 3306 | Allow |
| 2 | `scan-01` | Every device | Allow |
| 3 | `adm-01` | Router, switches, access points, servers | Allow |
| 4 | Finance, Customer service, Warehouse | `fin-01` application | Allow |
| 5 | CEO laptop (reserved address) | `fin-01` reports | Allow |
| 6 | Staff VLANs | `dc-01`: DNS, logins, time | Allow |
| 7 | Office staff (everyone else) | `fin-01` | Block |
| 8 | Security VLAN | Anything except `nvr-01` | Block |
| 9 | Guest Wi-Fi | Anything inside | Block |
| 10 | Anything else | Anything | Block (the implicit last rule) |

The scanner is allowed through every rule so that vulnerability scans see every device,
as in the sister project.

Each rule will be tested before and after it is applied. The results will be recorded with
the evidence in Phase 4.
