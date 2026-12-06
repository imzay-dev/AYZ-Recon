import socket
import errno

def discover_host(target, port):
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as con:
    con.settimeout(0.5)

    try:
      connection = con.connect_ex((target,port))
      if connection == 0:
        status = "reachable"
      elif connection == errno.ECONNREFUSED:
        status = "reachable"
      elif connection == errno.ETIMEDOUT:
        status = "unknown"
      else:
        status = "unknown"
    except OSError:
      status = "unknown"
    return {
      "status":status,
      "port":port,
      "method":"tcp",
      "target": target,
    }
