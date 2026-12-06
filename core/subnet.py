import ipaddress

def analyse(target):
  try:
    target = ipaddress.ip_network(target, strict=False)
  except ValueError:
    return {
        "valid": False,
        "error": "Invalid subnet address"
    }

  hosts = target.hosts()
  first_host = next(hosts, None)
  if target.prefixlen <= 30:
    last_host = target.broadcast_address - 1
  elif target.prefixlen == 31:
    last_host = target.broadcast_address
  else:
    last_host = target.network_address
  if target.prefixlen <= 30:
    usable_addresses = target.num_addresses - 2
  else:
    usable_addresses = target.num_addresses
  return{
    "number of addresses": target.num_addresses,
    "first usable host": str(first_host),
    "last usable host": str(last_host),
    "number of usable addresses": usable_addresses,
    "network addresses": str(target.network_address),
    "broadcast addresses": str(target.broadcast_address),
    "subnet mask": str(target.netmask),
    "CIDR notation": f"/{target.prefixlen}",
  }

if __name__=="__main__":
  user = input("Enter target")
  results= analyse(user)
  print(results)