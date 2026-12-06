
import socket
import errno


def discover_host(target, port, timeout=0.5):
    if not isinstance(target, str) or not target.strip():
        raise ValueError("Target must be a valid IP address or hostname")

    if isinstance(port, bool) or not isinstance(port, int):
        raise ValueError("Port must be an integer")

    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535")

    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero")

    target = target.strip()

    try:
        with socket.create_connection(
            (target, port),
            timeout=timeout
        ):
            status = "reachable"
            error = None

    except ConnectionRefusedError:
        status = "reachable"
        error = None

    except TimeoutError as e:
        status = "unknown"
        error = str(e)

    except OSError as e:
        if e.errno == errno.ECONNREFUSED:
            status = "reachable"
            error = None
        else:
            status = "unknown"
            error = str(e)

    result = {
        "status": status,
        "port": port,
        "method": "tcp",
        "target": target
    }

    if error:
        result["error"] = error

    return result
  