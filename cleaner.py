import os
import shutil
import subprocess
from pathlib import Path

def delete_file_or_folder(target):
    target_path = Path(target)
    if target_path.exists():
        try:
            if target_path.is_dir():
                shutil.rmtree(target_path, ignore_errors=True)
            else:
                target_path.unlink()
        except PermissionError:
            print(f"Permission denied to delete {target}, skipping.")
        except Exception as e:
            print(f"Failed to delete {target}: {e}")

def terminate_process(process_name):
    try:
        subprocess.run(['taskkill', '/f', '/im', process_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass  # Ignore errors

def get_path(exe_name):
    path = input(f"Enter full path to {exe_name} (e.g., C:\\Path\\To\\{exe_name}): ").strip('"')
    return str(Path(path).parent)

def clean_files(base_path, app_name):
    if not base_path:
        print(f"{app_name} path not provided.")
        return

    base = Path(base_path) / f"{app_name}.app"
    paths_to_clean = ['logs', 'crashes', 'data', 'citizen']
    for subdir in paths_to_clean:
        delete_file_or_folder(base / subdir)

    print(f"{app_name} files cleaned successfully.")

def clean_app_data():
    appdata = os.getenv('APPDATA')
    local_appdata = os.getenv('LOCALAPPDATA')

    delete_file_or_folder(Path(appdata) / 'CitizenFX')
    delete_file_or_folder(Path(local_appdata) / 'DigitalEntitlements')

    print("AppData cleaned successfully.")

def clean_windows_temp():
    systemroot = os.getenv('SystemRoot')
    delete_file_or_folder(Path(systemroot) / 'Temp')
    delete_file_or_folder(Path(systemroot) / 'Prefetch')
    print("Windows temp folders cleaned.")

def remove_xbox_apps():
    xbox_apps = [
        'Microsoft.XboxApp', 'Microsoft.XboxGameOverlay', 'Microsoft.XboxGamingOverlay',
        'Microsoft.XboxSpeechToTextOverlay', 'Microsoft.XboxIdentityProvider', 'Microsoft.Xbox.TCUI',
        'Microsoft.XboxGameCallableUI', 'Microsoft.GamingServices', 'Microsoft.GamingApp'
    ]
    for app in xbox_apps:
        try:
            subprocess.run(
                ['powershell', '-Command', f'Get-AppxPackage *{app}* | Remove-AppxPackage -AllUsers'],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
        except Exception:
            pass
    print("Xbox apps removal attempted.")

def disable_xbox_services():
    try:
        subprocess.run(
            ['powershell', '-Command', 'Get-Service Xbox* | Stop-Service -Force'],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        subprocess.run(
            ['powershell', '-Command', 'Get-Service Xbox* | Set-Service -StartupType Disabled'],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        print("Xbox services disabled.")
    except Exception:
        pass

# MAIN FUNCTION
def main():
    print("FiveM/RedM Cleaner for Python")

    fivem_path = get_path('FiveM.exe')
    clean_files(fivem_path, 'FiveM')

    redm_path = get_path('RedM.exe')
    clean_files(redm_path, 'RedM')

    clean_app_data()
    clean_windows_temp()
    remove_xbox_apps()
    disable_xbox_services()

    print("Cleaning complete.")

if __name__ == "__main__":
    main()
