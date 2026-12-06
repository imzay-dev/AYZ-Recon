import socket , errno

ports = [22, 53 , 443,]
def scan_port(target, port):
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as con:
    con.settimeout(0.9)
    try:
      connection = con.connect_ex((target, port))
      if connection == 0:
        status ="open"
      elif connection == errno.ECONNREFUSED:
        status = "closed"
      elif connection == errno.ETIMEDOUT:
        status = "unknown"
      else:
        status= "unknown"
      return{
        "target":target,
        "port":port,
        "status":status
      }
    except (TimeoutError, OSError) as error:
            return {
                "target": target,
                "port": port,
                "status": "unknown",
                "error": str(error)
            }

def scan_ports(target, ports):
  results = []
  attempted_ports = []
  unknown = []
  open_ports  = [] 
  closed  = []
  for port in ports:
    result = scan_port(target, port)
    results.append(result)
    attempted_ports.append(port)
    if result['status'] == "open":
      open_ports.append(port)
    elif result['status'] == "closed":
      closed.append(port)
    elif result['status'] == "unknown":
      unknown.append(port)
  print("\n--- SCAN SUMMARY ---")
  print(f"Attempted ports: {attempted_ports}")
  print(f"Open ports: {open_ports}")
  print(f"Closed ports: {closed}")
  print(f"Unknown: {unknown}")
  return results
      


if __name__ == "__main__":
  print(scan_ports("127.0.0.1", ports))