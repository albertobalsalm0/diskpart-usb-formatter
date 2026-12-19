import ctypes
import subprocess

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def run_diskpart(commands):
    result = subprocess.run(
        ["diskpart"],
        input=commands,
        text=True,
        capture_output=True,
        encoding="oem",
        errors="replace"
    )
    return result.stdout, result.stderr

def main():
    if not is_admin():
        print("Error: You must run this app as Administrator.")
        return

    print("Listing available disks...\n")
    output, _ = run_diskpart("list disk\nexit\n")
    print(output)

    disk_num = input("Enter the USB disk number to format (e.g., 1): ").strip()
    if not disk_num.isdigit() or disk_num == "0":
        print("Invalid input or primary system disk (0) selected. Operation canceled.")
        return

    fs = input("File system (NTFS / FAT32 / exFAT) [Default: NTFS]: ").strip().upper()
    if fs not in ("NTFS", "FAT32", "EXFAT"):
        fs = "NTFS"

    confirm = input(f"WARNING: Disk {disk_num} will be completely erased ({fs}). Continue? (Y/N): ").strip().upper()
    if confirm != "Y":
        print("Operation canceled.")
        return

    commands = (
        f"select disk {disk_num}\n"
        "clean\n"
        "create partition primary\n"
        f"format fs={fs} quick\n"
        "assign\n"
        "exit\n"
    )

    print("\nFormatting disk, please wait...")
    output, error = run_diskpart(commands)
    print(output)
    if error:
        print("Error:", error)

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
