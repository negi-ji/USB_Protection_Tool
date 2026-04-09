# USB Malware Detection & Protection System


A real-time USB protection tool that detects malicious files using a hybrid approach combining Machine Learning, signature-based detection, and rule-based filtering. Includes a GUI interface, quarantine system, and restore functionality.

![alt text](<Screenshot 2026-04-08 022321.png>)

---

##  Features

###  Real-Time USB Monitoring
- Automatically detects USB insertion
- Scans only removable drives (no system drive interference)
- Prevents repeated scanning using smart state tracking

---

###  Hybrid Detection Engine

| Technique | Description |
|----------|------------|
| Allow List | Skips trusted files |
| Hash Detection | Detects known malware using MD5 signatures |
| Rule-Based Detection | Flags suspicious files (.exe, autorun.inf, hidden files) |
| Machine Learning | Detects unknown threats using entropy + file size |

---

###  Secure Quarantine System
- Suspicious files are moved to a **safe quarantine folder**
- File extension changed to `.quarantine` (prevents execution)
- Metadata stored for original file path

---

###  Restore Functionality
- User can selectively restore quarantined files
- Files are restored to their original USB location
- Safety check ensures USB is connected before restore

---

###  GUI Interface
- Clean Windows-style interface (Tkinter)
- Progress bar for scanning
- Real-time logs display
- Buttons:
  - Restore File
  - Open Quarantine

---

##  Machine Learning Model

- Features used:
  - File Size
  - Byte Entropy
- Model:
  - Trained using Scikit-learn (e.g., Random Forest)
- Purpose:
  - Detect unknown/suspicious files beyond known signatures

---

##  Project Structure
#  USB Malware Detection & Protection System

A real-time USB security tool that detects and prevents malicious files using a **hybrid approach combining Machine Learning, Signature-based detection, and Rule-based filtering**, with a user-friendly GUI and safe quarantine system.

---

##  Features

###  Real-Time USB Monitoring
- Automatically detects USB insertion
- Scans only removable drives (no system drive interference)
- Prevents repeated scanning using smart state tracking

---

###  Hybrid Detection Engine

| Technique | Description |
|----------|------------|
| Allow List | Skips trusted files |
| Hash Detection | Detects known malware using MD5 signatures |
| Rule-Based Detection | Flags suspicious files (.exe, autorun.inf, hidden files) |
| Machine Learning | Detects unknown threats using entropy + file size |

---

###  Secure Quarantine System
- Suspicious files are moved to a **safe quarantine folder**
- File extension changed to `.quarantine` (prevents execution)
- Metadata stored for original file path

---

###  Restore Functionality
- User can selectively restore quarantined files
- Files are restored to their original USB location
- Safety check ensures USB is connected before restore

---

###  GUI Interface
- Clean Windows-style interface (Tkinter)
- Progress bar for scanning
- Real-time logs display
- Buttons:
  - Restore File
  - Open Quarantine

---

##  Machine Learning Model

- Features used:
  - File Size
  - Byte Entropy
- Model:
  - Trained using Scikit-learn (e.g., Random Forest)
- Purpose:
  - Detect unknown/suspicious files beyond known signatures

---

##  Project Structure
USB_Protection_Tool/
│
├── detector/ # USB detection logic
├── scanner/ # File scanning system
├── security/ # Hash + rule-based detection
├── ml_model/ # ML model + prediction
├── gui/ # GUI application
│
├── data/ # Malware hashes + allow list
├── quarantine/ # Isolated suspicious files
│
├── run.py # Entry point
└── README.md


---

##  Installation (User)

1. Run `USB_Protection_Setup.exe`
2. Follow installation steps
3. Launch from Desktop shortcut

---

##  How It Works

1. USB is inserted  
2. System detects new removable drive  
3. Files are scanned using:
   - Hash check
   - Rule engine
   - ML model  
4. Suspicious files:
   - Prompt user OR auto-quarantine  
5. User can restore files anytime  

---

##  Limitations

- Not a full antivirus solution
- Limited malware hash database
- Basic ML feature set
- No behavioral analysis (static only)

---

##  Future Improvements

- Larger malware dataset integration
- Auto-updating hash database
- Advanced ML features (byte histogram, n-grams)
- Background service (system-level protection)
- Cloud-based threat intelligence

---

##  Tech Stack

- Python
- Tkinter (GUI)
- Scikit-learn (ML)
- PyInstaller (Executable)
- Inno Setup (Installer)

---

##  Use Cases

- USB security for personal systems
- Educational cybersecurity project
- Demonstration of hybrid detection systems

---

##  Author

**Sushil Singh**

---

##  License

This project is for educational and research purposes only.