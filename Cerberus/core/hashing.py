import hashlib

def generate_hashes(filepath):
    algorithms = ["md5", "sha1", "sha256"]
    results = {}

    for algo in algorithms:
        h = hashlib.new(algo)
        with open(filepath, "rb") as f:
            while chunk := f.read(4096):
                h.update(chunk)
        results[algo] = h.hexdigest()

    return results