#!/usr/bin/env python3

import argparse
import ipaddress
import sys


def calculate_subnet(ip_address: str, cidr: int) -> None:
    """Calculate and display IPv4 subnet information."""

    try:
        interface = ipaddress.IPv4Interface(f"{ip_address}/{cidr}")
        network = interface.network
    except ipaddress.AddressValueError:
        print(f"Error: '{ip_address}' is not a valid IPv4 address.")
        sys.exit(1)
    except ipaddress.NetmaskValueError:
        print(f"Error: '/{cidr}' is not a valid IPv4 CIDR prefix.")
        sys.exit(1)

    total_addresses = network.num_addresses

    # /31 and /32 have special addressing rules.
    if cidr <= 30:
        first_usable = network.network_address + 1
        last_usable = network.broadcast_address - 1
        usable_hosts = total_addresses - 2
        usable_range = f"{first_usable} - {last_usable}"
    elif cidr == 31:
        # Both addresses can be used on point-to-point links.
        first_usable = network.network_address
        last_usable = network.broadcast_address
        usable_hosts = 2
        usable_range = f"{first_usable} - {last_usable}"
    else:  # /32
        first_usable = network.network_address
        last_usable = network.network_address
        usable_hosts = 1
        usable_range = str(first_usable)

    print("\nSubnet Information")
    print("-" * 45)
    print(f"Input IP Address   : {interface.ip}")
    print(f"CIDR Prefix       : /{cidr}")
    print(f"Subnet Mask       : {network.netmask}")
    print(f"Wildcard Mask     : {network.hostmask}")
    print(f"Network Address   : {network.network_address}")
    print(f"Broadcast Address : {network.broadcast_address}")
    print(f"Usable Host Range : {usable_range}")
    print(f"Total Addresses   : {total_addresses}")
    print(f"Usable Hosts      : {usable_hosts}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Calculate the network address, broadcast address, subnet mask, "
            "and usable host range for an IPv4 network."
        )
    )

    parser.add_argument(
        "ip",
        help="IPv4 address, for example: 192.168.1.70"
    )

    parser.add_argument(
        "cidr",
        type=int,
        help="CIDR prefix between 0 and 32, for example: 26"
    )

    args = parser.parse_args()

    if not 0 <= args.cidr <= 32:
        parser.error("CIDR prefix must be between 0 and 32.")

    calculate_subnet(args.ip, args.cidr)


if __name__ == "__main__":
    main()