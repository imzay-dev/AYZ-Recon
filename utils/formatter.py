
from datetime import datetime, timezone

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def display_scan_results(results):
    if not results:
        console.print(
            Panel(
                "[yellow]No scan results available.[/yellow]",
                title="AYZ Recon"
            )
        )
        return

    table = Table(title="AYZ Recon - Port Scan Results")

    table.add_column("Target")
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
            str(result.get("target", "N/A")),
            str(result.get("port", "N/A")),
            f"[{colour}]{status.upper()}[/{colour}]",
            str(result.get("service", "unknown"))
        )

    console.print(table)


def display_info(result):
    if not result or not result.get("valid", False):
        console.print(
            Panel(
                "[red]IP validation failed.[/red]",
                title="AYZ Recon"
            )
        )
        return

    console.print(
        Panel(
            f"IP address: {result.get('address', 'N/A')}\n"
            f"Version: {result.get('version', 'N/A')}\n"
            f"Category: {result.get('category', 'N/A')}\n"
            f"Link local: {result.get('is_link_local', False)}\n"
            f"Loopback: {result.get('is_loopback', False)}\n"
            f"Global: {result.get('is_global', False)}\n"
            f"Private: {result.get('is_private', False)}",
            title="AYZ Recon - IP Intelligence"
        )
    )


def format_scan_results(results, validation=None, subnet=None, discovery=None):
    results = results or []

    open_ports = []
    closed_ports = []
    unknown_ports = []

    for result in results:
        status = result.get("status", "unknown")

        if status == "open":
            open_ports.append(result)
        elif status == "closed":
            closed_ports.append(result)
        else:
            unknown_ports.append(result)

    target = None

    if validation and validation.get("valid"):
        target = validation.get("address")
    elif results:
        target = results[0].get("target")

    return {
        "tool": "AYZ Recon",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "target": target,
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
    if not result or not result.get("valid", False):
        console.print("[red]Subnet analysis failed.[/red]")
        return

    table = Table(title="AYZ Recon - Subnet Intelligence")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    for key, value in result.items():
        if key != "valid":
            table.add_row(str(key), str(value))

    console.print(table)


def display_discovery_result(result):
    if not result:
        console.print("[yellow]No discovery results available.[/yellow]")
        return

    table = Table(title="AYZ Recon - Host Discovery")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    for key, value in result.items():
        table.add_row(str(key), str(value))

    console.print(table)
  