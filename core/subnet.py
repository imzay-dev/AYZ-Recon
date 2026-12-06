
import ipaddress


def analyse(target):
    if not isinstance(target, str) or not target.strip():
        return {
            "valid": False,
            "error": "Invalid subnet address"
        }

    try:
        target = ipaddress.ip_network(target.strip(), strict=False)
    except ValueError:
        return {
            "valid": False,
            "error": "Invalid subnet address"
        }

    hosts = target.hosts()
    first_host = next(hosts, None)

    if target.version == 4:
        if target.prefixlen <= 30:
            last_host = target.broadcast_address - 1
            usable_addresses = target.num_addresses - 2
        elif target.prefixlen == 31:
            last_host = target.broadcast_address
            usable_addresses = 2
        else:
            last_host = target.network_address
            usable_addresses = 1

        broadcast_address = str(target.broadcast_address)
        subnet_mask = str(target.netmask)

    else:
        last_host = target[-1]
        usable_addresses = target.num_addresses
        broadcast_address = None
        subnet_mask = str(target.netmask)

    return {
        "valid": True,
        "IP version": target.version,
        "number of addresses": target.num_addresses,
        "first usable host": str(first_host) if first_host else None,
        "last usable host": str(last_host),
        "number of usable addresses": usable_addresses,
        "network addresses": str(target.network_address),
        "broadcast addresses": broadcast_address,
        "subnet mask": subnet_mask,
        "CIDR notation": f"/{target.prefixlen}"
    }


if __name__ == "__main__":
    user = input("Enter target: ")
    results = analyse(user)
    print(results)
    