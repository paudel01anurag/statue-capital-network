# Statue Capital Network

> **Status: in progress.** The design (Phase 0) was completed on 26 December 2026: the
> devices, the eight VLANs, the address plan, the access rules and the routing method are
> decided and written down. Switching (Phase 1) and routing between VLANs (Phase 2) were
> built and tested in Packet Tracer the same day: a finance workstation reaches an office
> workstation through the router, one hop away
> ([BUILD-01](records/BUILD-01-switching-and-routing.md)). No access rules are in place
> yet, so every VLAN can still reach every other. The [phase list](#phases) below shows
> what is done.

> **This is a simulation.** Statue Capital Inc. is a fictional company. The network is
> built in Cisco Packet Tracer, a network simulator, not on real equipment. Every approval
> in these records is simulated by the author.

The office and warehouse network of Statue Capital Inc., designed and configured by hand:
VLANs, an 802.1Q trunk, routing between VLANs, DHCP, DNS, access rules and NAT. It is the
sister project of the
[Statue Capital Inc. Vulnerability Management Program](https://github.com/paudel01anurag/statue-capital-vulnerability-management).
That project scanned and fixed the company's servers in a cloud lab. This one designs the
office network those servers and staff sit on. It is a design of the office network, not
the lab the scans ran on.

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/network-dark.svg">
  <img src="assets/network-light.svg" alt="Network architecture: the cloud web servers and remote staff reach the edge router rtr-01 from the internet. rtr-01 connects over an 802.1Q trunk to the core switch sw-core, which trunks to the warehouse switch sw-wh. Eight VLANs hang off the two switches." width="100%">
</picture>

One edge router, `rtr-01`, connects the site to the internet and routes between the
VLANs. The core switch, `sw-core`, serves the office. The warehouse switch, `sw-wh`,
serves the warehouse floor and is joined to `sw-core` by a trunk. The two web servers
live in the cloud and reach the finance server over a site-to-site VPN. The diagram is
drawn by [`scripts/make_network.py`](scripts/make_network.py).

## Design

| Document | What it holds |
|---|---|
| [Address plan](design/address-plan.md) | The eight VLANs, their sizes and their address ranges |
| [Access rules](design/access-rules.md) | Who may talk to whom, as planned |
| [DEC-001](records/DEC-001-router-on-a-stick.md) | Why the VLANs are routed by a router on a stick |

## Records

| Record | Date | What |
|---|---|---|
| [BUILD-01](records/BUILD-01-switching-and-routing.md) | 26 Dec 2026 | VLANs, trunks, access ports and routing between VLANs, with six checks |

## Phases

| Phase | What | Status |
|---|---|---|
| 0 | Design: devices, VLANs, address plan, access rules, routing method | Done, 26 Dec 2026 |
| 1 | Switching: VLANs, access ports, 802.1Q trunk, spanning tree | Done, 26 Dec 2026 ([BUILD-01](records/BUILD-01-switching-and-routing.md)) |
| 2 | Routing: subinterfaces on `rtr-01`, default gateways | Done, 26 Dec 2026 ([BUILD-01](records/BUILD-01-switching-and-routing.md)) |
| 3 | DHCP and DNS: scopes on `dc-01`, relay on `rtr-01`, guest pool, reservations | Not started |
| 4 | Access rules: the planned rules, tested before and after | Not started |
| 5 | NAT: one public address shared by the whole site | Not started |
| 6 | Verify and publish: saved configs, test results, screenshots | Not started |

## Repository layout

| Folder | Contents |
|---|---|
| `assets/` | The architecture diagram, light and dark |
| `scripts/` | The script that draws the diagram |
| `design/` | The address plan and the access rules |
| `records/` | Decision and change records, dated |
| `packet-tracer/` | The Packet Tracer file |
| `configs/` | Configurations saved from each device |
| `evidence/` | Command output and screenshots that back each record |
