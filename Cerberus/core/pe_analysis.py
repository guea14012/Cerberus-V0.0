import pefile

def analyze_pe(filepath):
    try:
        pe = pefile.PE(filepath)
        return {
            "EntryPoint": hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint),
            "Sections": len(pe.sections),
            "SuspiciousAPI": detect_suspicious_api(pe)
        }
    except:
        return None

def detect_suspicious_api(pe):
    suspicious = []
    keywords = ["VirtualAlloc", "WriteProcessMemory", "CreateRemoteThread"]

    for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        for imp in entry.imports:
            if imp.name:
                name = imp.name.decode()
                for key in keywords:
                    if key in name:
                        suspicious.append(name)

    return suspicious