import argparse
import sys
import nmap
import requests
from urllib.parse import urlparse
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

PORTS_TO_SCAN = "22,80,443,8080"
SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "X-Content-Type-Options"
]

def print_banner():
    """Prints the application banner."""
    print(Fore.CYAN + Style.BRIGHT + """
    =========================================
            PyAudit-Scanner v1.0
    Automated Security & Reconnaissance Tool
    =========================================
    """)

def scan_ports(target):
    """
    Scans predefined ports on the target using Nmap with version detection.
    """
    print(Fore.BLUE + f"[*] Starting Nmap scan on {target} (Ports: {PORTS_TO_SCAN})...")
    nm = nmap.PortScanner()
    
    try:
        # -sV: Probe open ports to determine service/version info
        # -Pn: Treat all hosts as online (skip host discovery)
        nm.scan(hosts=target, arguments=f'-p {PORTS_TO_SCAN} -sV -Pn')
        
        if not nm.all_hosts():
            print(Fore.RED + f"[-] Host {target} seems down or could not be resolved.")
            return

        for host in nm.all_hosts():
            hostname = nm[host].hostname()
            display_name = f"{host} ({hostname})" if hostname else host
            print(Fore.CYAN + f"\n[+] Scan report for {display_name}:")
            
            for proto in nm[host].all_protocols():
                print(Fore.YELLOW + f"[+] Protocol: {proto.upper()}")
                ports = nm[host][proto].keys()
                for port in sorted(ports):
                    state = nm[host][proto][port]['state']
                    name = nm[host][proto][port]['name']
                    version = nm[host][proto][port].get('version', '')
                    
                    if state == 'open':
                        print(Fore.GREEN + f"    Port {port}:\t{state}\t{name}\t{version}")
                    else:
                        print(Fore.RED + f"    Port {port}:\t{state}\t{name}")
                    
    except nmap.PortScannerError as e:
        print(Fore.RED + f"[!] Nmap Error: {e}")
    except Exception as e:
        print(Fore.RED + f"[!] Unexpected Error during port scan: {e}")

def check_security_headers(url):
    """
    Analyzes HTTP security headers of the target URL.
    """
    # Ensure URL has a scheme
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url

    print(Fore.BLUE + f"\n[*] Analyzing HTTP Security Headers for {url}...")
    
    try:
        response = requests.get(url, timeout=10)
        headers = response.headers
        
        for header in SECURITY_HEADERS:
            if header in headers:
                print(Fore.GREEN + f"    [+] {header}: Found")
            else:
                print(Fore.RED + f"    [-] {header}: Missing")
                
    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"[!] HTTP Request failed: {e}")

def extract_domain_or_ip(target):
    """Extracts cleanly the hostname or IP for Nmap from a given URL or IP string."""
    parsed = urlparse(target)
    if parsed.netloc:
        return parsed.netloc
    return target.replace("http://", "").replace("https://", "").split('/')[0]

def main():
    parser = argparse.ArgumentParser(description="PyAudit-Scanner: Automated Security Audit Tool")
    parser.add_argument("target", help="The target IP address or URL to scan")
    args = parser.parse_args()

    print_banner()
    
    nmap_target = extract_domain_or_ip(args.target)
    
    scan_ports(nmap_target)
    check_security_headers(args.target)
    
    print(Fore.CYAN + "\n[*] Audit completed.")

if __name__ == "__main__":
    main()