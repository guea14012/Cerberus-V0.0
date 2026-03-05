import re

def extract_iocs(filepath):
    with open(filepath, "rb") as f:
        data = f.read().decode(errors="ignore")

    urls = re.findall(r"http[s]?://[^\s\"']+", data)
    ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", data)

    return {"urls": urls[:5], "ips": ips[:5]}