# Access rules

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer.

| | |
|---|---|
| Version | 2, 26 December 2026 (version 1: 25 December 2026) |
| Status | Planned. Being configured and tested in Phase 4 |

VLANs separate traffic; access rules decide what may cross between them. Routing between
VLANs allows everything by default, so these rules live on `rtr-01`, where every packet
between VLANs passes. Each VLAN gets one extended access list, applied inbound on its
subinterface, so unwanted traffic is dropped where it enters the router. Rules are read
top to bottom and the first match wins.

Traffic inside one VLAN never reaches the router, so these rules cannot filter it. That is
the job of each host's own firewall, as on `fin-01` in the sister project.

| # | From | To | Decision | In the lab |
|---|---|---|---|---|
| 1 | Cloud web servers, over the site-to-site VPN | `fin-01`, TCP 3306 | Allow | Design only: the VPN is not built |
| 2 | `scan-01` | Every device | Allow, with replies | Yes |
| 3 | `adm-01` | Router, switches, servers | Allow, with replies | Yes |
| 4 | Finance, Customer service, Warehouse | `fin-01` application | Allow | Web (HTTP and HTTPS) stands in for the application |
| 5 | CEO laptop (fixed address 172.20.0.67) | `fin-01` | Allow | Yes |
| 6 | Staff VLANs | `dc-01`: DNS 53, Kerberos 88, LDAP 389, SMB 445, time 123, and DHCP 67 | Allow | Yes |
| 7 | Office staff (everyone else) | `fin-01` | Block | Yes |
| 8 | Security VLAN | Anything through the router | Block | Yes |
| 9 | Guest Wi-Fi | Anything inside | Block (internet only) | Yes |
| 10 | Staff VLANs | The internet | Allow | Tested in Phase 5 |
| 11 | Anything else inside | Anything inside | Block | Yes |

## Changes from version 1

- **Rule 10 added.** Version 1 ended with "anything else: block", which would also have
  blocked staff from the internet. Each staff list now denies the inside network and then
  allows everything else.
- **Rule 8 simplified.** The cameras and `nvr-01` share VLAN 50, so camera traffic to the
  recorder never reaches the router. The router blocks everything the Security VLAN sends
  through it.
- **Replies.** Router access lists do not remember conversations, so each list lets replies
  go back to the IT management VLAN, for `adm-01` and `scan-01`.
- **DHCP.** Each staff list allows DHCP requests first; otherwise devices could not get or
  renew an address.

The scanner is allowed through every rule so that vulnerability scans see every device,
as in the sister project.

Each rule is tested before and after it is applied. The results are recorded with the
evidence in Phase 4.
