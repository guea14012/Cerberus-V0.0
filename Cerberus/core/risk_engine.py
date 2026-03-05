def calculate_risk(entropy, iocs, pe_info):
    score = 0

    if entropy > 7.5:
        score += 30

    if iocs["urls"] or iocs["ips"]:
        score += 20

    if pe_info and pe_info["SuspiciousAPI"]:
        score += 30

    if pe_info:
        score += 10

    return min(score, 100)