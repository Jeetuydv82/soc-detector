import random
from datetime import datetime, timedelta

OUTPUT_FILE = "traffic.log"

NORMAL_REQUESTS = 2500

NORMAL_IPS = [
    "10.0.0.10",
    "10.0.0.11",
    "10.0.0.12",
    "10.0.0.13",
    "10.0.0.14",
    "192.168.1.20",
    "192.168.1.21",
]

NORMAL_PATHS = [
    "/",
    "/index.html",
    "/about",
    "/products",
    "/contact",
    "/login",
    "/api/users",
    "/api/products",
    "/static/app.js",
    "/static/style.css",
]

METHODS = ["GET", "GET", "GET", "GET", "POST"]

STATUS_CODES = [200, 200, 200, 200, 201, 304, 404]

USER_AGENTS = [
    "Mozilla/5.0",
    "Chrome/151.0",
    "Firefox/142.0",
    "Safari/605.1.15",
]


def random_ip():
    return random.choice(NORMAL_IPS)


def random_path():
    return random.choice(NORMAL_PATHS)


def create_log_line(timestamp, ip, method, path, status, size, user_agent):
    return (
        f'{ip} - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] '
        f'"{method} {path} HTTP/1.1" {status} {size} "-" "{user_agent}"'
    )


def generate_normal_logs(start_time):
    logs = []

    for _ in range(NORMAL_REQUESTS):
        timestamp = start_time + timedelta(
            seconds=random.randint(0, 3600)
        )

        ip = random_ip()
        method = random.choice(METHODS)
        path = random_path()
        status = random.choice(STATUS_CODES)
        size = random.randint(500, 5000)
        user_agent = random.choice(USER_AGENTS)

        logs.append(
            create_log_line(
                timestamp,
                ip,
                method,
                path,
                status,
                size,
                user_agent,
            )
        )

    return logs


def generate_ddos_logs(start_time):
    logs = []

    attacker_ip = "192.168.1.100"

    for i in range(150):
        timestamp = start_time + timedelta(
            seconds=120,
            milliseconds=i * 100
        )

        logs.append(
            create_log_line(
                timestamp,
                attacker_ip,
                "GET",
                "/",
                200,
                random.randint(400, 1000),
                "Bot/1.0",
            )
        )

    return logs


def generate_bruteforce_logs(start_time):
    logs = []

    attacker_ip = "203.0.113.45"

    for i in range(25):
        timestamp = start_time + timedelta(
            seconds=600 + i * 2
        )

        logs.append(
            create_log_line(
                timestamp,
                attacker_ip,
                "POST",
                "/login",
                401,
                612,
                "Mozilla/5.0",
            )
        )

    return logs


def generate_probing_logs(start_time):
    logs = []

    attacker_ip = "198.51.100.78"

    suspicious_paths = [
        "/admin",
        "/wp-admin",
        "/wp-login.php",
        "/.env",
        "/config.php",
        "/phpmyadmin",
        "/backup",
        "/server-status",
        "/api/debug",
        "/test",
        "/robots.txt.bak",
        "/database.sql",
        "/.git/config",
        "/admin/login",
    ]

    for i, path in enumerate(suspicious_paths):
        timestamp = start_time + timedelta(
            seconds=900 + i * 3
        )

        logs.append(
            create_log_line(
                timestamp,
                attacker_ip,
                "GET",
                path,
                404,
                162,
                "Scanner/1.0",
            )
        )

    return logs


def main():
    print("🚀 Generating synthetic traffic logs with attack patterns...")

    start_time = datetime.now() - timedelta(hours=1)

    print(f"   Generating {NORMAL_REQUESTS} normal log lines...")
    normal_logs = generate_normal_logs(start_time)

    print("   Injecting attack patterns: DDoS, brute force, probing...")

    ddos_logs = generate_ddos_logs(start_time)
    brute_force_logs = generate_bruteforce_logs(start_time)
    probing_logs = generate_probing_logs(start_time)

    all_logs = (
        normal_logs
        + ddos_logs
        + brute_force_logs
        + probing_logs
    )

    random.shuffle(all_logs)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for log in all_logs:
            file.write(log + "\n")

    print(f"✅ Generated {len(all_logs)} log lines → {OUTPUT_FILE}")

    with open(OUTPUT_FILE, "rb") as file:
        size = len(file.read())

    print(f"   Total log size: {size / 1024:.1f} KB")
    print("📌 Injected attacks:")
    print("   • DDoS: 150 rapid requests from 192.168.1.100")
    print("   • Brute force: 25× failed logins (401) from 203.0.113.45")
    print("   • Probing: 14× suspicious paths (404s) from 198.51.100.78")


if __name__ == "__main__":
    main()

