
import socket
import errno

ports = [22, 53, 443]


def scan_port(target, port, timeout=0.9):
    if not isinstance(target, str) or not target.strip():
        raise ValueError("Target must be a valid IP address or hostname")

    if isinstance(port, bool) or not isinstance(port, int):
        raise ValueError("Port must be an integer")

    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535")

    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero")

    target = target.strip()
    error = None

    try:
        with socket.create_connection((target, port), timeout=timeout):
            status = "open"

        return {
            "target": target,
            "port": port,
            "status": status
        }

    except ConnectionRefusedError:
        status = "closed"

    except TimeoutError as e:
        status = "unknown"
        error = str(e)

    except OSError as e:
        if e.errno == errno.ECONNREFUSED:
            status = "closed"
        else:
            status = "unknown"
            error = str(e)

    result = {
        "target": target,
        "port": port,
        "status": status
    }

    if error:
        result["error"] = error

    return result


def scan_ports(target, ports, timeout=0.9):
    results = []
    attempted_ports = []
    open_ports = []
    closed_ports = []
    unknown_ports = []

    for port in ports:
        result = scan_port(target, port, timeout)
        results.append(result)
        attempted_ports.append(port)

        if result["status"] == "open":
            open_ports.append(port)
        elif result["status"] == "closed":
            closed_ports.append(port)
        else:
            unknown_ports.append(port)

    print("\n--- SCAN SUMMARY ---")
    print(f"Attempted ports: {attempted_ports}")
    print(f"Open ports: {open_ports}")
    print(f"Closed ports: {closed_ports}")
    print(f"Unknown: {unknown_ports}")

    return results


if __name__ == "__main__":
    print(scan_ports("127.0.0.1", ports))
  