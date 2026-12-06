


import json
import re
from pathlib import Path
from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()


def save_json_report(report, filename="ayz_report.json"):
    if not isinstance(report, dict):
        raise ValueError("Report must be a dictionary")

    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("Invalid report filename")

    if Path(filename).name != filename:
        raise ValueError("Invalid report filename")

    if not filename.lower().endswith(".json"):
        raise ValueError("Report filename must end with .json")

    if not re.fullmatch(r"[A-Za-z0-9_.-]+", filename):
        raise ValueError("Report filename contains invalid characters")

    report_dir = Path(__file__).resolve().parent.parent / "reports"

    try:
        report_dir.mkdir(parents=True, exist_ok=True)

        report_path = (report_dir / filename).resolve()

        if report_path.parent != report_dir.resolve():
            raise ValueError("Invalid report path")

        with report_path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, default=str)

        return str(report_path)

    except (OSError, TypeError, ValueError) as error:
        raise RuntimeError(f"Failed to save report: {error}") from error


def success(message):
    print(f"{Fore.GREEN}[+] {message}{Style.RESET_ALL}")


def warning(message):
    print(f"{Fore.YELLOW}[!] {message}{Style.RESET_ALL}")


def failure(message):
    print(f"{Fore.RED}[-] {message}{Style.RESET_ALL}")
    