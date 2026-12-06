
import ipaddress


def validate_ip(target):
    if not isinstance(target, str) or not target.strip():
        return {
            "valid": False,
            "address": None,
            "version": None,
            "category": None,
            "error": "Invalid IP address"
        }

    try:
        ip = ipaddress.ip_address(target.strip())

    except ValueError:
        return {
            "valid": False,
            "address": None,
            "version": None,
            "category": None,
            "error": "Invalid IP address"
        }

    if ip.is_loopback:
        category = "loopback"
    elif ip.is_link_local:
        category = "link local"
    elif ip.is_private:
        category = "private"
    elif ip.is_global:
        category = "global"
    else:
        category = "special purpose"

    return {
        "valid": True,
        "address": str(ip),
        "version": ip.version,
        "category": category,
        "is_private": ip.is_private,
        "is_global": ip.is_global,
        "is_loopback": ip.is_loopback,
        "is_link_local": ip.is_link_local
    }


if __name__ == "__main__":
    user = input("Enter IP: ")
    result = validate_ip(user)
    print(result)
    