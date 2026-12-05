import platform
import subprocess


def main():
    system = platform.system()
    print(f"Detected operating system: {system}")
    if system == "Windows":
        command = [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-PSDrive -PSProvider FileSystem | "
            "Select-Object Name, @{Name='FreeSpaceGB'; "
            "Expression={[math]::Round($_.Free / 1GB, 2)}} | "
            "Format-Table -AutoSize",
        ]
    elif system in ("Linux", "Darwin"):
        command = ["df", "-h"]   # df -h shows disk space in human-readable format
    else:
        raise OSError(f"Unsupported operating system: {system}")

    print(f"Running command: {' '.join(command)}")
    subprocess.run(command, check=True)


if __name__ == "__main__":
    print("Checking free disk space...")
    main()
    print("Free disk space check completed.")