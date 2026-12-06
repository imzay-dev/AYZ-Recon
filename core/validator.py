import ipaddress


def validate_ip(target):
  try:
    ip = ipaddress.ip_address(target.strip())
  except ValueError:
    print("Invalid Ip address")
    return{
      "valid": False,
      "category":None
    }
  if ip.is_loopback:
    category = "Loopback"
  elif ip.is_link_local:
    category = "Link local"
  elif ip.is_private:
    category = "private"
  elif ip.is_global:
    category = "Global"
  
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
  user = input("Enter Ip: ")
  result= validate_ip(user)
  print(result)