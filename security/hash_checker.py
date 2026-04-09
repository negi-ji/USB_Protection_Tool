import hashlib

def get_file_hash(file_path):
    hasher = hashlib.md5()

    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except:
        return None


def is_known_malware(file_hash):
    try:
        with open("data/malware_hashes.txt", "r") as f:
            hashes = f.read().splitlines()
        return file_hash in hashes
    except:
        return False


def is_allowed(file_hash):
    try:
        with open("data/allow_list.txt", "r") as f:
            allowed = f.read().splitlines()
        return file_hash in allowed
    except:
        return False