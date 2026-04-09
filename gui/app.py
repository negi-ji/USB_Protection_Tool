import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import threading
import time
import os
import shutil

from detector.usb_detector import get_drives
from scanner.file_scanner import scan_usb
from security.hash_checker import get_file_hash, is_known_malware, is_allowed
from security.rules import check_rules
from ml_model.predict import predict_file


QUARANTINE_FOLDER = "quarantine"
os.makedirs(QUARANTINE_FOLDER, exist_ok=True)

scanned_drives = set()


# 🔹 Logging
def log(message):
    output_box.insert(tk.END, message + "\n")
    output_box.see(tk.END)


# 🔴 Quarantine (SAFE + metadata)
def move_to_quarantine(file_path):
    new_name = str(int(time.time())) + "_" + os.path.basename(file_path) + ".quarantine"
    new_path = os.path.join(QUARANTINE_FOLDER, new_name)

    try:
        shutil.move(file_path, new_path)

        # Save original path
        with open(new_path + ".meta", "w") as f:
            f.write(file_path)

        log(f"MOVED → {new_path}")

    except Exception as e:
        log(f"ERROR: {e}")


# 🔵 Restore window (SELECT FILE)
def restore_file():
    files = os.listdir(QUARANTINE_FOLDER)
    q_files = [f for f in files if f.endswith(".quarantine")]

    if not q_files:
        messagebox.showinfo("Info", "No quarantined files")
        return

    win = tk.Toplevel(root)
    win.title("Restore File")
    win.geometry("400x300")

    listbox = tk.Listbox(win, width=50)
    listbox.pack(pady=10, fill="both", expand=True)

    for f in q_files:
        listbox.insert(tk.END, f)

    def restore_selected():
        selected = listbox.curselection()

        if not selected:
            messagebox.showwarning("Warning", "Select a file")
            return

        file_to_restore = listbox.get(selected[0])

        q_path = os.path.join(QUARANTINE_FOLDER, file_to_restore)
        meta_path = q_path + ".meta"

        if not os.path.exists(meta_path):
            messagebox.showerror("Error", "Metadata missing")
            return

        with open(meta_path, "r") as f:
            original_path = f.read()

        if not os.path.exists(os.path.dirname(original_path)):
            messagebox.showwarning("Warning", "Original USB not connected!")
            return

        try:
            shutil.move(q_path, original_path)
            os.remove(meta_path)

            log(f"RESTORED → {original_path}")

            listbox.delete(selected[0])

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(win, text="Restore Selected", command=restore_selected).pack(pady=5)


# 🔥 Scan function
def scan_drive(drive):
    files = scan_usb(drive)

    total = len(files)
    if total == 0:
        return

    progress["maximum"] = total
    progress["value"] = 0

    for i, f in enumerate(files):
        log(f"Checking: {f}")

        file_hash = get_file_hash(f)

        # Allow list
        if file_hash and is_allowed(file_hash):
            log("Trusted")
            continue

        # Known malware
        if file_hash and is_known_malware(file_hash):
            log("ALERT: Malware")
            move_to_quarantine(f)
            continue

        # Rules
        rule_result = check_rules(f)
        if rule_result:
            log(f"Rule: {rule_result}")

            if messagebox.askyesno("Warning", f"{f}\n\n{rule_result}\n\nQuarantine?"):
                move_to_quarantine(f)

            continue

        # ML
        result = predict_file(f)

        if result == 1:
            log(" suspicious")
        else:
            log("Safe")

        progress["value"] = i + 1
        root.update_idletasks()


# 🔥 Monitor USB
def monitor_usb():
    global scanned_drives

    known_drives = set(get_drives())
    log("Monitoring USB...")

    while True:
        time.sleep(2)

        current_drives = set(get_drives())

        new_drives = current_drives - known_drives
        unscanned = current_drives - scanned_drives

        for drive in new_drives.union(unscanned):
            log(f"\nScanning USB: {drive}")
            scan_drive(drive)
            scanned_drives.add(drive)

        removed = known_drives - current_drives
        for d in removed:
            scanned_drives.discard(d)

        known_drives = current_drives


# 🔹 Start background thread
def start_monitor():
    threading.Thread(target=monitor_usb, daemon=True).start()


def open_quarantine():
    os.startfile("quarantine")


# 🎯 GUI
root = tk.Tk()
root.title("USB Protection Tool")
root.geometry("900x600")
root.configure(bg="#f5f5f5")


# 🔹 HEADER BAR
header_frame = tk.Frame(root, bg="#ffffff", height=60)
header_frame.pack(fill="x")

title = tk.Label(
    header_frame,
    text="USB Malware Protection",
    font=("Segoe UI", 16, "bold"),
    bg="#ffffff",
    fg="#333333"
)
title.pack(side="left", padx=15, pady=10)


# 🔹 STATUS BAR
status_frame = tk.Frame(root, bg="#f5f5f5")
status_frame.pack(fill="x", pady=5)

status_label = tk.Label(
    status_frame,
    text="Status: Idle",
    font=("Segoe UI", 10),
    bg="#f5f5f5",
    fg="#555555"
)
status_label.pack(side="left", padx=15)


# 🔹 PROGRESS BAR
style = ttk.Style()
style.theme_use("default")

style.configure(
    "TProgressbar",
    thickness=12,
    background="#4CAF50",
    troughcolor="#e0e0e0"
)

progress = ttk.Progressbar(root, orient="horizontal", length=850, mode="determinate")
progress.pack(pady=10)


# 🔹 OUTPUT AREA (CARD STYLE)
output_frame = tk.Frame(root, bg="#ffffff", bd=1, relief="solid")
output_frame.pack(padx=15, pady=10, fill="both", expand=True)

output_box = scrolledtext.ScrolledText(
    output_frame,
    bg="#ffffff",
    fg="#333333",
    insertbackground="black",
    font=("Consolas", 10),
    bd=0
)
output_box.pack(fill="both", expand=True, padx=5, pady=5)


# 🔻 BUTTON SECTION
bottom_frame = tk.Frame(root, bg="#f5f5f5")
bottom_frame.pack(fill="x", pady=10)

bottom_frame.columnconfigure(0, weight=1)


def styled_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg="#ffffff",
        fg="#333333",
        font=("Segoe UI", 10),
        relief="solid",
        bd=1,
        padx=12,
        pady=6,
        activebackground="#e0e0e0",
        cursor="hand2"
    )


restore_btn = styled_button(bottom_frame, "Restore File", restore_file)
restore_btn.grid(row=0, column=0, sticky="e", padx=5)

quarantine_btn = styled_button(bottom_frame, "Open Quarantine", open_quarantine)
quarantine_btn.grid(row=0, column=1, sticky="e", padx=10)


# 🔥 STATUS UPDATE FUNCTIONS
def set_status(text):
    status_label.config(text=f"Status: {text}")


# 🔥 MODIFY YOUR SCAN FUNCTION TO UPDATE STATUS
# Example:
# set_status("Scanning...")
# set_status("Idle")


# 🔥 START SYSTEM
set_status("Monitoring USB...")
start_monitor()

root.mainloop()