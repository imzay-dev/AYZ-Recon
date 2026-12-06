from datetime import datetime, timezone

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def display_scan_results(results):
    if not results:
        console.print(
            Panel("[yellow]No scan results available.[/yellow]",
                  title="AYZ Recon")
        )
        return

    table = Table(title="AYZ Recon - Port Scan Results")

    table.add_column("Port", justify="center")
    table.add_column("Status", justify="center")
    table.add_column("Service", justify="center")

    colours = {
        "open": "green",
        "closed": "red",
        "unknown": "yellow"
    }

    for result in results:
        status = result.get("status", "unknown")
        colour = colours.get(status, "yellow")

        table.add_row(
            str(result.get("port", "N/A")),
            f"[{colour}]{status.upper()}[/{colour}]",
            result.get("service", "unknown")
        )

    console.print(table)
  


def display_info(result):
  if not result['valid']:
    print(f"failure in the chain")
    return
  else:
    print("="*10)
    print("AYZ Recon")
    print("="*10)
    print(f"IP address:{result['address']}")
    print(f"Version:{result['version']}")
    print(f"Link local:{result['is_link_local']}")
    print(f"Loopback:{result['is_loopback']}")
    print(f"Global:{result['is_global']}")
    print(f"private:{result['is_private']}")



def format_scan_results(results, validation=None, subnet=None, discovery=None):
    open_ports = []
    closed_ports = []
    unknown_ports = []

    for result in results:
        status = result.get("status")

        if status == "open":
            open_ports.append(result)
        elif status == "closed":
            closed_ports.append(result)
        else:
            unknown_ports.append(result)

    return {
        "tool": "AYZ Recon",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "target": validation.get("address") if validation else (
            results[0]["target"] if results else None
        ),
        "ip_intelligence": validation,
        "subnet": subnet,
        "discovery": discovery,
        "summary": {
            "attempted": len(results),
            "open": len(open_ports),
            "closed": len(closed_ports),
            "unknown": len(unknown_ports)
        },
        "results": results
    }



def display_subnet_info(result):
    if not result.get("valid"):
        console.print("[red]Subnet analysis failed.[/red]")
        return

    table = Table(title="AYZ Recon - Subnet Intelligence")
    table.add_column("Property")
    table.add_column("Value")

    for key, value in result.items():
        if key != "valid":
            table.add_row(key, str(value))

    console.print(table)






def display_subnet_info(result):
    if result.get("valid") is False:
        console.print("[red]Invalid subnet information[/red]")
        return

    table = Table(title="Subnet Information")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    for key, value in result.items():
        table.add_row(str(key), str(value))

    console.print(table)


def display_discovery_result(result):
    table = Table(title="Host Discovery")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    for key, value in result.items():
        table.add_row(str(key), str(value))

    console.print(table)