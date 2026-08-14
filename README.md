PYHTON PORT SCANNER

A simple TCP port scanner built with python to idenitfy open ports and common services on a traget host.

FEATURES
- Scan a specified range of TCP ports
- Detect open ports
- Identify common services
- Resolve hostnames to IP addresses
- Validate port ranges
- Handle invalid hostnames
- Measure scan duration
- Use command-line arguments

TECHNOLOGIES USED
- Python 3
- Socket programming
- TCP/IP
- argparse
- time module

REQUIREMENTS
- Python 3.x
- Internet connection for scanning external hosts

USAGE

Run the scanner using:

bash
python scanner.py <target> <start_port> <end_port>