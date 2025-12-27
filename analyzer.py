import argparse
import re
import json
from collections import Counter
from pathlib import Path
from colorama import Fore, Style, init
init(autoreset=True)


help_text = f"""
{Fore.CYAN}================================
        SSH Log Analyzer
{Fore.YELLOW}     Author: Petar Miketa
{Fore.CYAN}================================{Style.RESET_ALL}
"""

# Patterns
IP_REGEX = re.compile(r"from\s+(\d{1,3}(?:\.\d{1,3}){3})")

# CLI
def parse_args():
    parser = argparse.ArgumentParser(
        description=help_text,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--file", required=True, help="Path to SSH auth log file")
    parser.add_argument("--threshold", type=int, default=5, help="Alert threshold")
    parser.add_argument("--export", help="Export report as JSON")
    return parser.parse_args()


# Parsing
def extract_failed_ips(lines):
    ips = []
    for line in lines:
        if "Failed password" not in line:
            continue
        match = IP_REGEX.search(line)
        if match:
            ips.append(match.group(1))
    return ips

# Report
def build_report(counts, threshold):
    top = counts.most_common(10)
    alerts = [(ip, c) for ip, c in counts.items() if c >= threshold]

    return {
        "total_failed_attempts": sum(counts.values()),
        "unique_ips": len(counts),
        "threshold": threshold,
        "top_ips": [{"ip": ip, "failed_attempts": c} for ip, c in top],
        "alerts": [{"ip": ip, "failed_attempts": c} for ip, c in sorted(alerts, key=lambda x: x[1], reverse=True)],
        "recommendations": [
            "Block offending IPs (firewall/security group)",
            "Enable fail2ban to auto-ban brute-force IPs",
            "Disable password authentication and use SSH keys",
            "Disable root login over SSH",
        ],
    }

# Output
def print_report(report):
    print(f"{Fore.CYAN}\n=== SSH Log Analyzer CLI ==={Style.RESET_ALL}\n")

    print(f"Total failed attempts: {report['total_failed_attempts']}")
    print(f"Unique IPs: {report['unique_ips']}")
    print(f"Alert threshold: {report['threshold']}\n")

    print(f"{Fore.CYAN}Top IPs:{Style.RESET_ALL}")
    print("--------------------------------")
    for item in report["top_ips"]:
        print(f"{item['ip']:<16}  {item['failed_attempts']}")
    print("--------------------------------\n")

    if report["alerts"]:
        print(f"{Fore.GREEN}[ALERT] Potential brute-force sources detected:{Style.RESET_ALL}")
        for item in report["alerts"]:
            print(f"{Fore.GREEN} - {item['ip']} ({item['failed_attempts']} fails){Style.RESET_ALL}")
    else:
        print(f"{Fore.WHITE}[OK] No IP exceeded the threshold.{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}Recommendations:{Style.RESET_ALL}")
    for rec in report["recommendations"]:
        print(f" - {rec}")
    print("")


# Main
def main():
    args = parse_args()

    log_path = Path(args.file)
    if not log_path.exists():
        raise FileNotFoundError(f"Log file not found: {log_path}")

    with log_path.open("r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    ips = extract_failed_ips(lines)
    counts = Counter(ips)

    report = build_report(counts, args.threshold)
    print_report(report)

    if args.export:
        Path(args.export).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"[+] Exported report to: {args.export}")

if __name__ == "__main__":
    main()
