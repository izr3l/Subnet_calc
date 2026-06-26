# Subnet Calculator

A simple, command-line IPv4 subnet calculator written in Python. This tool calculates and displays detailed subnet information including network addresses, broadcast addresses, subnet masks, wildcard masks, and usable host ranges based on an IP address and a CIDR prefix.

## Features

- Calculates Subnet Mask and Wildcard Mask.
- Determines Network Address and Broadcast Address.
- Computes Usable Host Range, Total Addresses, and Usable Hosts.
- Correctly handles special CIDR cases like `/31` (point-to-point links) and `/32` (single host routes).
- Input validation for both IP addresses and CIDR prefixes.
- Zero external dependencies (uses only standard library modules `argparse` and `ipaddress`).

## Requirements

- Python 3.3 or higher (due to the use of the `ipaddress` module).

## Usage

Run the script from the command line, providing an IPv4 address and a CIDR prefix as positional arguments.

```bash
python subnet_calc.py <ip_address> <cidr_prefix>
```

### Arguments

- `ip_address`: A valid IPv4 address (e.g., `192.168.1.70`).
- `cidr_prefix`: A valid CIDR prefix between 0 and 32 (e.g., `26`).

## Examples

**Example 1: Standard /29 Subnet**

```bash
$ python subnet_calc.py 192.168.1.70 29

Subnet Information
---------------------------------------------
Input IP Address   : 192.168.1.70
CIDR Prefix       : /29
Subnet Mask       : 255.255.255.248
Wildcard Mask     : 0.0.0.7
Network Address   : 192.168.1.64
Broadcast Address : 192.168.1.71
Usable Host Range : 192.168.1.65 - 192.168.1.70
Total Addresses   : 8
Usable Hosts      : 6
```

**Example 2: Point-to-Point /31 Subnet**

```bash
$ python subnet_calc.py 10.0.0.1 31

Subnet Information
---------------------------------------------
Input IP Address   : 10.0.0.1
CIDR Prefix       : /31
Subnet Mask       : 255.255.255.254
Wildcard Mask     : 0.0.0.1
Network Address   : 10.0.0.0
Broadcast Address : 10.0.0.1
Usable Host Range : 10.0.0.0 - 10.0.0.1
Total Addresses   : 2
Usable Hosts      : 2
```

## Help

To view the help message and usage instructions:

```bash
$ python subnet_calc.py -h
usage: subnet_calc.py [-h] ip cidr

Calculate the network address, broadcast address, subnet mask, and usable host range for an IPv4 network.

positional arguments:
  ip          IPv4 address, for example: 192.168.1.70
  cidr        CIDR prefix between 0 and 32, for example: 26

options:
  -h, --help  show this help message and exit
```
