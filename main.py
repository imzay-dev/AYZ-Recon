
import ipaddress

from core.validator import validate_ip
from core.subnet import analyse
from core.discovery import discover_host
from core.scanner import scan_ports

from utils.formatter import (
    display_info,
    display_subnet_info,
    display_discovery_result,
    display_scan_results,
    format_scan_results
)

from utils.logger import (
    save_json_report,
    success,
    warning,
    failure
)

from rich.console import Console
from rich.panel import Panel

console = Console()



def show_menu():
    console.print("""
[bold cyan]
##############################
#        _  __   __ _____    #
#       / \ \ \ / /|__  /    #
#      / _ \ \ V /   / /     #
#     / ___ \ | |   / /_     #
#    /_/   \_\|_|  /____|    #
############################## 
[/bold cyan]
[bold white]       A Y Z   R E C O N[/bold white]
[dim] Network Reconnaissance Toolkit[/dim]

[bold cyan]╔══════════════════════════════════╗
║            MAIN MENU             ║
╠══════════════════════════════════╣
║  [green]1.[/green] IP Address Intelligence    ║
║  [green]2.[/green] Subnet Analysis            ║
║  [green]3.[/green] Host Discovery             ║
║  [green]4.[/green] TCP Port Scanner           ║
║  [green]5.[/green] Full Reconnaissance        ║
║  [red]6.[/red] Exit                       ║
╚══════════════════════════════════╝[/bold cyan]
""")

    while True:
        choice = input("AYZ Recon >> ").strip()

        if choice in ("1", "2", "3", "4", "5", "6"):
            return int(choice)

        failure("Invalid choice. Select a number from 1 to 6.")
    

choice = show_menu()
choice = show_menu()

if choice == 1:
    print("IP Intelligence selected")

elif choice == 2:
    print("Subnet Analysis selected")

elif choice == 3:
    print("Host Discovery selected")

elif choice == 4:
    print("Port Scanner selected")

elif choice == 5:
    print("Full Reconnaissance selected")

elif choice == 6:
    print("Goodbye!")


def get_target():
    while True:
        target = input("\nEnter target IP address: ").strip()
        result = validate_ip(target)

        if result.get("valid"):
            return result

        failure("Please enter a valid IPv4 or IPv6 address.")


def get_subnet(target):
    while True:
        user_subnet = input(
            "\nEnter custom subnet (CIDR), or press Enter for automatic: "
        ).strip()

        if not user_subnet:
            prefix = 32 if ":" not in target else 128
            network = ipaddress.ip_network(
                f"{target}/{prefix}",
                strict=True
            )
        else:
            try:
                network = ipaddress.ip_network(
                    user_subnet,
                    strict=False
                )
            except ValueError:
                failure("Invalid subnet. Try again.")
                continue

        address = ipaddress.ip_address(target)

        if address.version != network.version or address not in network:
            failure("The target IP must belong to the selected subnet.")
            continue

        return analyse(str(network))


def get_discovery_port():
    while True:
        value = input("\nDiscovery TCP port [443]: ").strip()

        if not value:
            return 443

        try:
            port = int(value)
            if 1 <= port <= 65535:
                return port
        except ValueError:
            pass

        failure("Enter a valid port between 1 and 65535.")


def get_scan_ports():
    default_ports = [22, 53, 80, 443, 8080]

    while True:
        value = input(
            "\nPorts to scan (comma-separated) "
            "[22,53,80,443,8080]: "
        ).strip()

        if not value:
            return default_ports

        try:
            ports = list(dict.fromkeys(
                int(item.strip()) for item in value.split(",")
            ))

            if not ports:
                raise ValueError

            if len(ports) > 100:
                failure("Maximum 100 ports per scan.")
                continue

            if any(port < 1 or port > 65535 for port in ports):
                raise ValueError

            return ports

        except ValueError:
            failure("Enter valid comma-separated port numbers.")


def main():
    while True:
        choice = show_menu()

        if choice == 1:
            
            validation = get_target()
            display_info(validation)

        elif choice == 2:
            
            validation = get_target()
            subnet = get_subnet(validation["address"])
            display_subnet_info(subnet)

        elif choice == 3:
            
            validation = get_target()
            port = get_discovery_port()
            discovery = discover_host(validation["address"], port)
            display_discovery_result(discovery)

        elif choice == 4:
            
            validation = get_target()
            ports = get_scan_ports()
            results = scan_ports(validation["address"], ports)
            display_scan_results(results)

        elif choice == 5:
            
            run_full_recon()

        elif choice == 6:
            success("Exiting AYZ Recon. Goodbye!")
            break
if __name__ == "__main__":
    main()
  