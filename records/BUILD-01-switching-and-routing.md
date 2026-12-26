# BUILD-01: Switching (Phase 1) and routing between VLANs (Phase 2)

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer 9.0.1. Every approval in this record is simulated by the author.

| | |
|---|---|
| Record ID | BUILD-01 |
| Date | 26 December 2026 |
| Devices | `rtr-01` (Cisco 2911), `sw-core` and `sw-wh` (Cisco 2960-24TT) |
| Status | Done |

## Scope of the simulation

The lab has one test device in each VLAN, not every device in the design. One device per
VLAN is enough to test every path and every access rule.

| Switch port | Device | VLAN |
|---|---|---|
| `sw-core` Fa0/1 | `ws-finance` | 10 Finance |
| `sw-core` Fa0/2 | `ws-cs` | 20 Customer service |
| `sw-core` Fa0/3 | `ws-office` | 30 Office staff |
| `sw-core` Fa0/4, Fa0/5 | `fin-01`, `dc-01` | 60 Servers |
| `sw-core` Fa0/6 | `adm-01` | 70 IT management |
| `sw-wh` Fa0/1 | `ws-wh` | 40 Warehouse |
| `sw-wh` Fa0/2 | `cam-test` | 50 Security |
| `sw-wh` Fa0/3 | `guest-test` | 99 Guest Wi-Fi |

Limits of the simulation: the Packet Tracer 2960 does not supply power over Ethernet, which
real cameras and access points would need, and the guest device is wired for now.

## What was configured

**Phase 1, switching**

1. All eight VLANs created and named on `sw-core`. VLANs 40, 50, 70 and 99 created on
   `sw-wh`. `sw-core` needs the warehouse VLANs too, because warehouse traffic passes
   through it on the way to the router.
2. `sw-core` Gi0/1 to `rtr-01`: an 802.1Q trunk carrying every VLAN.
3. `sw-core` Gi0/2 to `sw-wh` Gi0/1: an 802.1Q trunk limited to VLANs 40, 50, 70 and 99.
   The other VLANs have no reason to reach the warehouse switch.
4. Each device port set as an access port in its VLAN, with PortFast.
5. `no ip domain-lookup` on all three devices, and every configuration saved to startup.

**Phase 2, routing between VLANs (router on a stick, see [DEC-001](DEC-001-router-on-a-stick.md))**

1. `rtr-01` Gi0/0 enabled. It carries no address itself.
2. One subinterface per VLAN, Gi0/0.10 to Gi0/0.99, each tagged with its VLAN and holding
   that VLAN's gateway address from the [address plan](../design/address-plan.md).
3. Fixed addresses on `fin-01` (172.20.0.226) and `dc-01` (172.20.0.227). Temporary fixed
   addresses on `ws-finance` and `ws-office` for testing; they move to DHCP in Phase 3.

The saved configurations are in [`configs/`](../configs/).

## Checks

| # | Check | Expected | Result | Evidence |
|---|---|---|---|---|
| 1 | `show vlan brief` on `sw-core` | Each device port in its VLAN; spare ports left in VLAN 1 | Pass | [screenshot](../evidence/2026-12-26-p1-sw-core-access-ports.png) |
| 2 | `show interfaces trunk` on `sw-core` | Gi0/1 carries all VLANs; Gi0/2 only 40, 50, 70, 99 | Pass | [screenshot](../evidence/2026-12-26-p1-sw-core-vlans-and-trunks.png) |
| 3 | `show vlan brief` and `show interfaces trunk` on `sw-wh` | Fa0/1 to 40, Fa0/2 to 50, Fa0/3 to 99; trunk carries 40, 50, 70, 99 | Pass | [VLANs](../evidence/2026-12-26-p1-sw-wh-vlans.png), [trunk](../evidence/2026-12-26-p1-sw-wh-trunk.png) |
| 4 | Remove VLAN 40 from `sw-core`, then put it back | VLAN 40 stays allowed on the trunk but drops out of "allowed and active", so warehouse traffic would stop at `sw-core` | Pass, VLAN 40 restored and confirmed by check 2 | [screenshot](../evidence/2026-12-26-p1-sw-core-vlan-40-removed-test.png) |
| 5 | `show ip interface brief` on `rtr-01` | Eight subinterfaces up/up with the planned gateway addresses | Pass | [screenshot](../evidence/2026-12-26-p2-rtr-01-subinterfaces.png) |
| 6 | Ping from `ws-finance` (VLAN 10) to `ws-office` (VLAN 30) | Fails before the subinterfaces exist; works after | Pass. Before: 4 of 4 lost. After: 3 of 4 replies, the first lost while addresses were looked up (ARP). TTL 127 shows one router hop | [screenshot](../evidence/2026-12-26-p2-ping-finance-to-office.png) |

## Known gaps, to close in later phases

- Spare switch ports are still enabled and in VLAN 1.
- The trunks still use VLAN 1 as the native VLAN.
- No passwords or SSH on any device yet.
- No access rules yet: every VLAN can reach every other VLAN through `rtr-01`.
