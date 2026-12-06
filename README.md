AYZ RECON 🔍

Network Reconnaissance Toolkit

AYZ RECON is a Python-based network reconnaissance toolkit designed to perform IP address intelligence, subnet analysis, host discovery, and TCP port scanning through a simple interactive command-line interface.

Built with Python, the tool combines modular network analysis functions with an attractive terminal interface powered by the Rich library.

🚀 Features

- IP Address Intelligence – Validate and retrieve information about IPv4 and IPv6 addresses.
- Subnet Analysis – Analyse network ranges using CIDR notation, including automatic subnet handling.
- Host Discovery – Check host availability using a configurable TCP port.
- TCP Port Scanner – Scan selected TCP ports to identify accessible services.
- Full Reconnaissance – Combine multiple reconnaissance operations into one workflow.
- Input Validation – Validate IP addresses, subnet ranges, and port numbers.
- JSON Reporting – Save reconnaissance results as JSON reports.
- Terminal Interface – Interactive menu with coloured output using Rich.
- Logging and Feedback – Display success messages, warnings, and errors.

🛠️ Technologies Used

- Python 3
- IPaddress
- Rich
- TCP Networking
- JSON

## 📁 Project Structure

```text
AYZ-RECON/
│
├── main.py
│
├── core/
│   ├── validator.py
│   ├── subnet.py
│   ├── discovery.py
│   └── scanner.py
│
├── utils/
│   ├── formatter.py
│   └── logger.py
│
└── README.md
```

📦 Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/AYZ-RECON.git

Navigate into the project directory:

cd AYZ-RECON

Install the required dependency:

pip install rich , colorama

▶️ Usage

Run the toolkit:

python main.py

Select an option from the interactive menu:

Option| Function
1| IP Address Intelligence
2| Subnet Analysis
3| Host Discovery
4| TCP Port Scanner
5| Full Reconnaissance
6| Exit

Follow the prompts to enter your target IP address, subnet, discovery port, or scan ports.

📋 Example

AYZ RECON
Network Reconnaissance Toolkit

MAIN MENU

1. IP Address Intelligence
2. Subnet Analysis
3. Host Discovery
4. TCP Port Scanner
5. Full Reconnaissance
6. Exit

AYZ Recon >> 1

Enter target IP address: 192.168.1.1

🔐 Disclaimer

AYZ RECON is intended for educational purposes, authorized security testing, and network administration.

Only scan networks, systems, and IP addresses that you own or have explicit permission to test.

The developer is not responsible for unauthorized or illegal use of this tool.

👨‍💻 Developer: ZAY 

Python Network Reconnaissance Project

---
 
⭐ If you find this project useful, consider giving it a star on GitHub.
