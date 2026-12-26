# BUILD-02: DHCP and DNS (Phase 3)

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer 9.0.1. Every approval in this record is simulated by the author.

| | |
|---|---|
| Record ID | BUILD-02 |
| Date | 26 December 2026 |
| Devices | `dc-01` (DHCP and DNS server), `rtr-01` (relay and guest pool) |
| Status | Done |

## What was configured

1. **Four DHCP pools on `dc-01`**, one per staff VLAN. Each pool hands out an address, the
   mask, the VLAN's gateway and `dc-01` as the DNS server.

   | Pool | Gateway | First address | Addresses | Kept out of the pool |
   |---|---|---|---|---|
   | Finance | 172.20.0.193 | 172.20.0.194 | 13 | |
   | CS | 172.20.0.209 | 172.20.0.210 | 13 | |
   | Office | 172.20.0.65 | 172.20.0.70 | 25 | .66 to .69, for the printer, the meeting-room display and the CEO laptop |
   | Warehouse | 172.20.0.97 | 172.20.0.100 | 27 | .98 and .99, for the two label printers |

2. **DHCP relay on `rtr-01`**: `ip helper-address 172.20.0.227` on the Finance, CS, Office
   and Warehouse subinterfaces. A DHCP request is a broadcast and does not cross the router
   on its own; the relay forwards it to `dc-01` and stamps it with the subinterface's
   address, which `dc-01` uses to pick the right pool.
3. **Guest pool on `rtr-01` itself** (172.20.0.2 to .62, gateway .1, public DNS 9.9.9.9),
   with the gateway address excluded. Guest requests are answered by the router and never
   reach `dc-01`.
4. **DNS on `dc-01`**: A records for `fin-01` (172.20.0.226) and `dc-01` (172.20.0.227).
5. Security, Servers and IT management have no pool: their devices use fixed addresses.

## Checks

| # | Check | Expected | Result | Evidence |
|---|---|---|---|---|
| 1 | `ws-finance` asks for an address | An address from the Finance pool | **Failed at first**: "DHCP request failed". Following the path from the PC to the server showed the DHCP service on `dc-01` was still switched off. Switched on, then passed | [failure](../evidence/2026-12-26-p3-dhcp-failed-service-off.png), [pools](../evidence/2026-12-26-p3-dc-01-dhcp-pools.png), [relay](../evidence/2026-12-26-p3-rtr-01-dhcp-relay.png) |
| 2 | `ws-finance`, `ws-cs`, `ws-wh` ask for addresses | Each from its own pool, two VLANs away from `dc-01` | Pass: 172.20.0.194, .211, .100, each with the right gateway and DNS | [ws-finance](../evidence/2026-12-26-p3-ws-finance-dhcp.png), [ws-cs](../evidence/2026-12-26-p3-ws-cs-dhcp.png), [ws-wh](../evidence/2026-12-26-p3-ws-wh-dhcp.png) |
| 3 | `guest-test` asks for an address | From `rtr-01`'s pool, not `dc-01` | Pass: 172.20.0.2, gateway .1, DNS 9.9.9.9 | [screenshot](../evidence/2026-12-26-p3-guest-test-dhcp-from-rtr-01.png) |
| 4 | `ws-office` moves from its temporary fixed address to DHCP | An address from .70, outside the kept range | Pass: 172.20.0.70 | [screenshot](../evidence/2026-12-26-p3-ws-office-dhcp.png) |
| 5 | `ws-finance` pings `fin-01` by name | The name resolves to 172.20.0.226 | Pass | [records](../evidence/2026-12-26-p3-dc-01-dns-records.png), [ping](../evidence/2026-12-26-p3-ws-finance-ping-fin-01-by-name.png) |

`ws-cs` received .211 rather than the first free address, .210. The most likely cause is an
earlier attempt that was offered .210 and timed out, leaving it held. DHCP addresses are
not predictable, which is why servers, printers and the CEO laptop use fixed addresses.

## Limits of the simulation

- Packet Tracer's DHCP server has no reservations, so the CEO laptop uses a fixed address,
  172.20.0.67, from the kept range instead of a reservation.
- `fin-01` and `dc-01` have no DNS server set, because their addresses were typed by hand.
  They cannot resolve names yet.
