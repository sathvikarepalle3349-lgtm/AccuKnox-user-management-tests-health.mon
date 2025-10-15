import requests
import psutil
import time
import logging
import datetime

# Setup logging (for both tools)
logging.basicConfig(
    filename="health_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------- OPTION 1: Application Health Checker ----------
def application_health_checker():
    urls = [
        "https://www.google.com",
        "https://www.github.com",
        "https://www.amazon.in",
        "https://www.wikipedia.org",
        "https://www.linkedin.com"
    ]

    print("\n🔍 Application Health Check Started...\n")
    while True:
        for url in urls:
            try:
                # Add User-Agent to avoid 403 errors (e.g., Wikipedia)
                headers = {"User-Agent": "Mozilla/5.0"}
                response = requests.get(url, headers=headers, timeout=5)

                if response.status_code == 200:
                    print(f"[{datetime.datetime.now()}] {url} is UP ✅")
                    logging.info(f"{url} is UP ✅")
                else:
                    print(f"[{datetime.datetime.now()}] {url} returned {response.status_code} ⚠️")
                    logging.warning(f"{url} returned status code {response.status_code}")
            except requests.exceptions.RequestException:
                print(f"[{datetime.datetime.now()}] {url} is DOWN ❌")
                logging.error(f"{url} is DOWN ❌")

        print("-" * 40)
        time.sleep(30)


# ---------- OPTION 2: System Health Monitor ----------
def system_health_monitor():
    CPU_THRESHOLD = 80
    MEMORY_THRESHOLD = 80
    DISK_THRESHOLD = 80

    print("\n💻 System Health Monitor Started...\n")
    while True:
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        print(f"[{datetime.datetime.now()}] CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

        if cpu > CPU_THRESHOLD:
            logging.warning(f"High CPU usage: {cpu}%")
            print("⚠️ Warning: High CPU usage!")
        if memory > MEMORY_THRESHOLD:
            logging.warning(f"High Memory usage: {memory}%")
            print("⚠️ Warning: High Memory usage!")
        if disk > DISK_THRESHOLD:
            logging.warning(f"High Disk usage: {disk}%")
            print("⚠️ Warning: High Disk usage!")

        print("-" * 40)
        time.sleep(5)


# ---------- MAIN MENU ----------
def main():
    print("\n🧠 HEALTH MONITOR MENU")
    print("1️⃣  Application Health Checker")
    print("2️⃣  System Health Monitor")
    print("3️⃣  Exit")

    choice = input("\n👉 Enter your choice (1/2/3): ")

    if choice == '1':
        application_health_checker()
    elif choice == '2':
        system_health_monitor()
    elif choice == '3':
        print("👋 Exiting... Stay Healthy!")
    else:
        print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
