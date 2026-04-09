import time
import os
import shutil
from datetime import datetime

from detector.usb_detector import get_drives
from scanner.file_scanner import scan_usb
from security.hash_checker import (
    get_file_hash,
    is_known_malware,
    is_allowed
)
from security.rules import check_rules
from ml_model.predict import predict_file


# 📁 Folders
QUARANTINE_FOLDER = "quarantine"
LOG_FILE = "log.txt"

os.makedirs(QUARANTINE_FOLDER, exist_ok=True)


# 🔹 Logging function
def log_action(file, action):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} | {file} | {action}\n")


# 🔹 Move file safely
def move_to_quarantine(file_path):
    new_name = str(int(time.time())) + "_" + os.path.basename(file_path)
    new_path = os.path.join(QUARANTINE_FOLDER, new_name)

    try:
        shutil.move(file_path, new_path)
        print(" Moved to quarantine:", new_path)
        log_action(file_path, "QUARANTINED")
    except Exception as e:
        print(" Move failed:", e)
        log_action(file_path, f"MOVE FAILED: {e}")


# 🔹 Start monitoring
known_drives = set(get_drives())

print(" Monitoring USB... (Ctrl+C to stop)")

while True:
    # put your logic here
    time.sleep(3)

    current_drives = set(get_drives())
    new_drives = current_drives - known_drives

    if new_drives:
        for drive in new_drives:
            print(f"\n[+] USB Inserted: {drive}")

            files = scan_usb(drive)

            for f in files:
                print("\nChecking:", f)

                file_hash = get_file_hash(f)
                print("Hash:", file_hash)

                # 🟢 1. ALLOW LIST (HIGHEST PRIORITY)
                if file_hash and is_allowed(file_hash):
                    print(" Trusted File (Allow List)")
                    log_action(f, "TRUSTED (ALLOW LIST)")
                    continue

                # 🔴 2. KNOWN MALWARE (HIGH CONFIDENCE)
                if file_hash and is_known_malware(file_hash):
                    print("Alert Known Malware Detected!")
                    log_action(f, "KNOWN MALWARE DETECTED")
                    move_to_quarantine(f)
                    continue

                # 🟠 3. RULE-BASED DETECTION (MEDIUM CONFIDENCE)
                rule_result = check_rules(f)
                if rule_result:
                    print(f" Rule Triggered: {rule_result}")
                    log_action(f, f"RULE TRIGGERED: {rule_result}")

                    choice = input("Move to quarantine? (y/n): ")
                    if choice.lower() == "y":
                        move_to_quarantine(f)
                    continue

                # 🧠 4. ML DETECTION (LOW CONFIDENCE)
                result = predict_file(f)

                if result == 1:
                    print(" Warning detected suspicious file (not confirmed)")
                    log_action(f, " SUSPICIOUS")

                else:
                    print(" Safe File")
                    log_action(f, "SAFE")

    # ✅ Update known drives
    known_drives = current_drives