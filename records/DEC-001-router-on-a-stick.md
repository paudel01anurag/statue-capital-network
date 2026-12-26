# DEC-001: Route between VLANs with a router on a stick

> Statue Capital Inc. is a fictional company. Every approval in this record is simulated
> by the author.

| | |
|---|---|
| Decision ID | DEC-001 |
| Date | 26 December 2026 |
| Decided by | IT Manager (simulated) |
| Status | Decided |

## The question

The eight VLANs are separate networks. Something must route between them, or a finance
workstation cannot reach `fin-01` in the Servers VLAN. Two options were compared.

| | Router on a stick | Layer 3 switch |
|---|---|---|
| How it works | One trunk from `sw-core` to `rtr-01`, split into one subinterface per VLAN. Traffic between VLANs goes up the trunk and back down | `sw-core` routes between VLANs itself |
| Speed | All traffic between VLANs shares one link | Routing at switch speed |
| Where the access rules live | All on `rtr-01` | Split between the switch and the router |
| Single point of failure | The trunk and the router | The switch |

## Decision

A router on a stick. About 50 devices fit comfortably on one trunk link, and every access
rule stays in one place, on `rtr-01`, which also holds NAT and the VPN.

## When this should change

If the site grows, or traffic between VLANs fills the trunk, routing should move to a
Layer 3 switch, keeping `rtr-01` for the internet edge only.

## Check

Done in Phase 2: from a workstation in each VLAN, ping its gateway and one device in
another VLAN, and save the output of `show ip interface brief` on `rtr-01` to `evidence/`.
