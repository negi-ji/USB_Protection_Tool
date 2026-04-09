import os

def scan_usb(path):
    collected_files = []

    for root, dirs, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)
            collected_files.append(full_path)

    return collected_files