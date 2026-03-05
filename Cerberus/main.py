#!/usr/bin/env python3

import argparse
import os
from core.hashing import generate_hashes
from core.entropy import calculate_entropy
from core.pe_analysis import analyze_pe
from core.ioc_extractor import extract_iocs
from core.risk_engine import calculate_risk
from utils.reporter import display_report
from utils.banner import show_banner

def main():
    parser = argparse.ArgumentParser(description="MalInsight - Static Malware Analyzer")
    parser.add_argument("-f", "--file", required=True, help="Target file")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print("File not found!")
        return

    show_banner()

    hashes = generate_hashes(args.file)
    entropy = calculate_entropy(args.file)
    pe_info = analyze_pe(args.file)
    iocs = extract_iocs(args.file)
    risk = calculate_risk(entropy, iocs, pe_info)

    display_report(args.file, hashes, entropy, pe_info, iocs, risk)

if __name__ == "__main__":
    main()