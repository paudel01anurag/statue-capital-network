# Statue Capital Network

> **Status: complete (version 1.0, 26 December 2026).** The network was designed (Phase 0)
> and built in Cisco Packet Tracer (Phases 1 to 5): eight VLANs on two switches, routing
> between them on one router, DHCP and DNS, six access lists and NAT to a simulated
> internet. Every phase has a record with its checks and the screenshots behind them:
> 32 checks, all with the expected result, one only after a fix
> ([BUILD-01](records/BUILD-01-switching-and-routing.md) to
> [BUILD-04](records/BUILD-04-nat.md)). Hardening the network devices themselves
> (passwords, SSH limited to the admin workstation, unused ports switched off) was left out
> of this version and is listed under [known gaps](#known-gaps) as future work.

> **This is a simulation.** Statue Capital Inc. is a fictional company. The network is
> built in Cisco Packet Tracer, a network simulator, not on real equipment. Every approval
> in these records is simulated by the author.

The office and warehouse network of Statue Capital Inc., designed and configured by hand:
VLANs, 802.1Q trunks, routing between VLANs, DHCP with relay, DNS, access lists and NAT. It
is the sister project of the
[Statue Capital Inc. Vulnerability Management Program](https://github.com/paudel01anurag/statue-capital-vulnerability-management).
That project scanned and fixed the company's servers in a cloud lab. This one designs the
office network those servers and staff sit on. It is a design and simulation of the office
network, not the lab the scans ran on.

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/network-dark.svg">
  <img src="assets/network-light.svg" alt="Network architecture: the cloud web servers and remote staff reach the edge router rtr-01 from the internet. rtr-01 connects over an 802.1Q trunk to the core switch sw-core, which trunks to the warehouse switch sw-wh. Eight VLANs hang off the two switches." width="100%">
</picture>

One edge router, `rtr-01`, connects the site to the internet and routes between the
VLANs. The core switch, `sw-core`, serves the office. The warehouse switch, `sw-wh`,
serves the warehouse floor and is joined to `sw-core` by a trunk. The two web servers
live in the cloud and reach the finance server over a site-to-site VPN, which is part of
the design but not of the lab. The diagram is drawn by
[`scripts/make_network.py`](scripts/make_network.py).

## The lab

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lab-dark.svg">
  <img src="assets/lab-light.svg" alt="Lab topology as built in Cisco Packet Tracer: rtr-01 (Cisco 2911) trunks to sw-core (Cisco 2960-24TT), which trunks to sw-wh (VLANs 40, 50, 70, 99). Eight test devices hang off sw-core and three off sw-wh, each labelled with its VLAN, address, DHCP or fixed, and switch port. rtr-01 G0/1 links to isp-rtr and web-test, a simulated internet on documentation addresses." width="100%">
</picture>

The same lab as it looks in Cisco Packet Tracer:

<img src="assets/lab-topology.png" alt="Screenshot of the lab in Cisco Packet Tracer: rtr-01 above sw-core and sw-wh, one test device per VLAN below them, and isp-rtr with web-test on the right." width="75%">

The drawn version above is made by [`scripts/make_lab.py`](scripts/make_lab.py) from the
lab file and the saved configurations; every model, port and address in it matches them.

The design has about 50 devices. The lab has one test device in each VLAN, which is enough
to test every path and every access rule, plus a second router and a web server that stand
in for the internet provider and a website. The lab file is in
[`packet-tracer/`](packet-tracer/) and the saved device configurations are in
[`configs/`](configs/).

| What was built | How it was checked |
|---|---|
| 8 VLANs; trunks to the router (all VLANs) and to the warehouse switch (only the 4 it needs) | `show vlan brief`, `show interfaces trunk`, and removing a VLAN to watch the warehouse lose its path |
| Routing between VLANs on 8 subinterfaces of one router (router on a stick) | A ping from Finance to Office, one router hop away |
| DHCP pools on the domain controller, reached through relay; a separate guest pool on the router | Four VLANs got addresses from the right pool; the first attempt failed and was traced to the DHCP service being off |
| Six access lists, one per VLAN | 14 tests, run before and after: what should pass passes, what should be blocked is blocked |
| NAT to one public address | A web page loads from the simulated internet; the translation table shows the private address mapped to the public one |

## Design

| Document | What it holds |
|---|---|
| [Address plan](design/address-plan.md) | The eight VLANs, their sizes and their address ranges, worked out by hand |
| [Access rules](design/access-rules.md) | Who may talk to whom, version 2 |
| [DEC-001](records/DEC-001-router-on-a-stick.md) | Why the VLANs are routed by a router on a stick |

## Records

| Record | Date | What | Checks |
|---|---|---|---|
| [BUILD-01](records/BUILD-01-switching-and-routing.md) | 26 Dec 2026 | VLANs, trunks, access ports and routing between VLANs | 6 |
| [BUILD-02](records/BUILD-02-dhcp-and-dns.md) | 26 Dec 2026 | DHCP pools and relay, the guest pool, DNS | 5, one passed after a fix |
| [BUILD-03](records/BUILD-03-access-rules.md) | 26 Dec 2026 | Six access lists, tested before and after | 14 |
| [BUILD-04](records/BUILD-04-nat.md) | 26 Dec 2026 | Internet edge, default route and NAT | 7, including one expected failure before NAT |

## Phases

| Phase | What | Status |
|---|---|---|
| 0 | Design: devices, VLANs, address plan, access rules, routing method | Done, 26 Dec 2026 |
| 1 | Switching: VLANs, access ports, 802.1Q trunks, spanning tree | Done, 26 Dec 2026 ([BUILD-01](records/BUILD-01-switching-and-routing.md)) |
| 2 | Routing: subinterfaces on `rtr-01`, default gateways | Done, 26 Dec 2026 ([BUILD-01](records/BUILD-01-switching-and-routing.md)) |
| 3 | DHCP and DNS: pools on `dc-01`, relay on `rtr-01`, guest pool, name records | Done, 26 Dec 2026 ([BUILD-02](records/BUILD-02-dhcp-and-dns.md)) |
| 4 | Access rules: six lists, tested before and after | Done, 26 Dec 2026 ([BUILD-03](records/BUILD-03-access-rules.md)) |
| 5 | NAT: one public address shared by the whole site | Done, 26 Dec 2026 ([BUILD-04](records/BUILD-04-nat.md)) |
| 6 | Hardening: device passwords, SSH from `adm-01` only, unused ports off, native VLAN | Not in version 1.0; future work |

## Address map

![Every address in 172.20.0.0/24 as a grid of 256 squares, 16 to a row. Each VLAN's block is coloured and labelled on the right: Guest Wi-Fi /26, Office staff /27, Warehouse /27, Security /27, IT management /27, Finance /28, Customer service /28, Servers /28, and a spare /28 at the end. Gateways, fixed devices and addresses handed out by DHCP in the lab are marked; network and broadcast addresses are hatched. The panel on the right works out 172.20.0.227 (dc-01): network .224/28, mask 255.255.255.240, gateway .225, usable .225 to .238, broadcast .239.](assets/address-map.png)

How the one /24 is split between the eight VLANs. Each row is 16 addresses, one /28, so a
/27 takes two rows and a /26 takes four. The squares in strong colour are addresses in use
in the lab: the gateway on `rtr-01` at the start of each block, the fixed devices, and the
addresses DHCP handed out during the tests. The panel shows how one address is worked out
to its network, mask, gateway and broadcast. The numbers behind it are in the
[address plan](design/address-plan.md).

## Known gaps

- **Network devices are not hardened** (future work, Phase 6). No passwords, no SSH, management not limited to
  `adm-01`; spare switch ports are enabled and in VLAN 1, and the trunks use VLAN 1 as the
  native VLAN.
- **The Servers VLAN has no access list.** Servers can start connections to any VLAN and to
  the internet.
- **Design only:** the site-to-site VPN to the cloud web servers (rule 1) and the staff VPN.
- **Simulation limits:** Packet Tracer's switches supply no power over Ethernet; its DHCP
  server has no reservations, so the CEO laptop uses a fixed address; the finance
  application is represented by `fin-01`'s web service; the servers have no DNS server set.

## Repository layout

| Folder | Contents |
|---|---|
| `assets/` | The architecture diagram and the lab topology, light and dark, the Packet Tracer screenshot and the address map |
| `scripts/` | The scripts that draw the architecture diagram and the lab topology |
| `design/` | The address plan and the access rules |
| `records/` | Decision and build records, dated |
| `packet-tracer/` | The Packet Tracer file |
| `configs/` | Configurations saved from each device |
| `evidence/` | Screenshots that back each record, named by date and phase |
