import math

def calculate_entropy(filepath):
    with open(filepath, "rb") as f:
        data = f.read()

    if not data:
        return 0

    entropy = 0
    for x in range(256):
        p_x = float(data.count(bytes([x]))) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log2(p_x)

    return round(entropy, 4)