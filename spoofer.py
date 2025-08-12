import winreg
import uuid
import ctypes
import sys

def is_admin():
    """Check if the script is running with admin privileges."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def change_machine_guid():
    try:
        reg_path = r"SOFTWARE\Microsoft\Cryptography"
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, reg_path, 0, winreg.KEY_SET_VALUE)
        new_guid = str(uuid.uuid4())
        winreg.SetValueEx(key, "MachineGuid", 0, winreg.REG_SZ, new_guid)
        winreg.CloseKey(key)
        print(f"MachineGuid changed to: {new_guid}")
    except PermissionError:
        print("Permission denied. Run the script as administrator.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if not is_admin():
        print("This script requires administrator privileges.")
        # Ask for elevation
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, __file__, None, 1)
    else:
        change_machine_guid()
