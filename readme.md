# FiveM/RedM Cleaner & Spoofer (Python)

you still need a new rockstar license (just go buy gta5 again)

---

## Files
`cleaner.py` - Cleans up FiveM/RedM folders, Xbox services/apps, and Windows temp directories.
`spoofer.py` - Safely changes the `MachineGuid` registry value. Requires admin rights.

---

## How to Use

### 1. Run `cleaner.py`

```bash
python cleaner.py
```

📝 You'll be prompted to enter the full path to your `FiveM.exe` and `RedM.exe`.

Example:
```
Enter full path to FiveM.exe (e.g., C:\Path\To\FiveM.exe):
```

This script will:
- Delete `logs`, `crashes`, `data`, and `citizen` folders from both FiveM and RedM
- Clean `AppData` and `LocalAppData` folders related to FiveM/RedM
- Remove Xbox-related apps
- Disable Xbox-related services
- Delete contents of `C:\Windows\Temp` and `C:\Windows\Prefetch`

---

### 2. Run `spoofer.py` (as Admin)

```bash
python spoofer.py
```

This script modifies your Windows registry to change the **Machine GUID**:
```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Cryptography\MachineGuid
```

If not run as admin, it will auto-request elevation.

On success:
```
MachineGuid changed to: {new-guid}
```

If not run with admin rights:
```
Permission denied. Run the script as administrator.
```

---

## Admin Privileges

To ensure full functionality:

- Right-click `cmd.exe` or your Python IDE and select **"Run as administrator"**  
OR  
- Let `spoofer.py` prompt you for admin rights automatically

---

## ⚠️ Disclaimer

This project performs operations that alter system files and registry settings.  
Use at your own risk. Always back up important data before proceeding.