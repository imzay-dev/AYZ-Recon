

import json
from pathlib import Path
from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()


def save_json_report(report, filename="ayz_report.json"):
    report_dir = Path(__file__).resolve().parent.parent / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)

    report_path = report_dir / filename

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return str(report_path)


def success(message):
    print(f"{Fore.GREEN}[+] {message}{Style.RESET_ALL}")


def warning(message):
    print(f"{Fore.YELLOW}[!] {message}{Style.RESET_ALL}")


def failure(message):
    print(f"{Fore.RED}[-] {message}{Style.RESET_ALL}")
  