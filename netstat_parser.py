import subprocess
import csv

def save_netstat_to_csv(filename="netstat_log.csv"):
    result = subprocess.check_output(["netstat", "-n"]).decode("utf-8", errors="ignore")
    lines = result.splitlines()[2:]  # skip header

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Proto", "Local Address", "Foreign Address", "State"])
        for line in lines:
            parts = line.split()
            writer.writerow(parts)

    print(f"Hasil netstat disimpan ke {filename}")

if __name__ == "__main__":
    save_netstat_to_csv()
