# Address plan

> Statue Capital Inc. is a fictional company. This network is a simulation built in Cisco
> Packet Tracer.

| | |
|---|---|
| Address block | 172.20.0.0/24, a private range |
| Worked out | 26 December 2026, by hand |
| Status | Final for Phase 1 |

## How the block was divided

Each VLAN is one subnet. Subnets were sized to the devices in each VLAN with room to grow,
then allocated **biggest first**, each starting where the previous one ended, so no
address is wasted between them. The eight VLANs use 240 of the 256 addresses;
172.20.0.240–.255 is spare.

| Size | Mask | Addresses | Usable |
|---|---|---|---|
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |

## Ranges

The gateway is the first usable address. It is the VLAN's subinterface on `rtr-01`.

| VLAN | Name | Network | Gateway | Last usable | Broadcast |
|---|---|---|---|---|---|
| 99 | Guest Wi-Fi | 172.20.0.0/26 | 172.20.0.1 | 172.20.0.62 | 172.20.0.63 |
| 30 | Office staff | 172.20.0.64/27 | 172.20.0.65 | 172.20.0.94 | 172.20.0.95 |
| 40 | Warehouse | 172.20.0.96/27 | 172.20.0.97 | 172.20.0.126 | 172.20.0.127 |
| 50 | Security | 172.20.0.128/27 | 172.20.0.129 | 172.20.0.158 | 172.20.0.159 |
| 70 | IT management | 172.20.0.160/27 | 172.20.0.161 | 172.20.0.190 | 172.20.0.191 |
| 10 | Finance | 172.20.0.192/28 | 172.20.0.193 | 172.20.0.206 | 172.20.0.207 |
| 20 | Customer service | 172.20.0.208/28 | 172.20.0.209 | 172.20.0.222 | 172.20.0.223 |
| 60 | Servers | 172.20.0.224/28 | 172.20.0.225 | 172.20.0.238 | 172.20.0.239 |

## What lives in each VLAN

| VLAN | Devices | Switch |
|---|---|---|
| 10 Finance | Finance manager and accountant workstations | `sw-core` |
| 20 Customer service | Three customer service workstations | `sw-core` |
| 30 Office staff | Eleven staff workstations including the CEO's and IT's everyday laptops, the office printer, the meeting-room display | `sw-core` |
| 40 Warehouse | Warehouse lead and associate workstations, two label printers, four handheld scanners | `sw-wh` |
| 50 Security | Eight IP cameras, the recorder `nvr-01`, the badge controller | both |
| 60 Servers | `fin-01` (finance and orders), `dc-01` (Active Directory, DNS, DHCP) | `sw-core` |
| 70 IT management | `adm-01` (admin workstation), `scan-01` (scanner), the management addresses of the router, switches and access points | `sw-core` |
| 99 Guest Wi-Fi | Visitors' phones and laptops, on the access points | both |

## Address assignment

| Who | How |
|---|---|
| Servers, router, switches, access points, cameras, printers | Fixed addresses |
| CEO laptop | Fixed address 172.20.0.67, from Office's kept range, so access rule 5 can name it. The design calls for a DHCP reservation; Packet Tracer's DHCP server has none |
| Other staff devices | DHCP from `dc-01`, relayed by `rtr-01` |
| Guest Wi-Fi | DHCP from a pool on `rtr-01`, so guests never reach `dc-01` |

## Fixed addresses used in the lab

| Device | Address |
|---|---|
| `fin-01` | 172.20.0.226 |
| `dc-01` | 172.20.0.227 |
| `adm-01` | 172.20.0.162 |
| `scan-01` | 172.20.0.163 |
| `ceo-laptop` | 172.20.0.67 |
| `cam-test` | 172.20.0.130 |

## The internet edge in the lab

These use ranges reserved for documentation (RFC 5737), which belong to no one.

| Network | Use |
|---|---|
| 203.0.113.0/30 | Link to the simulated ISP: `isp-rtr` .1, `rtr-01` .2, the company's one public address |
| 198.51.100.0/24 | The simulated internet: `isp-rtr` .1, `web-test` .10 |
