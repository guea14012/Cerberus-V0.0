from colorama import Fore, init
init(autoreset=True)

def display_report(file, hashes, entropy, pe_info, iocs, risk):
    print(f"[+] File: {file}")
    print(f"[+] Entropy: {entropy}")

    print("\n[HASHES]")
    for k, v in hashes.items():
        print(f" {k.upper()} : {v}")

    if pe_info:
        print("\n[PE INFO]")
        print(f" EntryPoint: {pe_info['EntryPoint']}")
        print(f" Sections: {pe_info['Sections']}")
        if pe_info["SuspiciousAPI"]:
            print(Fore.RED + " Suspicious API:")
            for api in pe_info["SuspiciousAPI"]:
                print("  -", api)

    print("\n[IOC]")
    for url in iocs["urls"]:
        print(" URL:", url)
    for ip in iocs["ips"]:
        print(" IP :", ip)

    print(Fore.YELLOW + f"\n[RISK SCORE]: {risk}/100")