import win32file

def get_drives():
    drives = []
    bitmask = win32file.GetLogicalDrives()

    for letter in range(26):
        if bitmask & (1 << letter):
            drive = f"{chr(65 + letter)}:\\"

            try:
                drive_type = win32file.GetDriveType(drive)

                # Only USB (removable)
                if drive_type == win32file.DRIVE_REMOVABLE:
                    drives.append(drive)

            except:
                pass

    return drives