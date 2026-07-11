import matplotlib.pyplot as plt


def make_report(
    stats,
    top=10,
    suspicious_threshold=10,):

    print("=" * 40)
    print("LOG REPORT")
    print("=" * 40)

    print("\nBasic Statistics")
    print("-" * 40)

    print(f"Total requests: {stats.total_logs}")
    print(f"Unique IPs: {stats.unique_ip_count}")
    print(f"Errors: {stats.total_errors}")
    print(f"Error percentage: {stats.error_percentage():.2f}%")

    print(f"\nTop {top} Endpoints")
    print("-" * 40)

    for endpoint, count in stats.top_endpoints(top):
        print(f"{endpoint}: {count}")

    print("\nSuspicious IPs:")
    print("-" * 40)

    suspicious = stats.suspicious_ips(suspicious_threshold)

    if not suspicious:
        print("None")

    else:
        for ip, count in suspicious.items():
            print(f"{ip}: {count} failed login attempts")

    print("\nRequests per hour")
    print("-" * 40)

    hourly_data = stats.requests_by_hour()

    for hour, count in hourly_data.items():
        print(f"{hour:02d}:00 -> {count}")

    create_hourly_chart(hourly_data)


def create_hourly_chart(hourly_data):
    hours = list(hourly_data.keys())
    requests = list(hourly_data.values())

    plt.figure(figsize=(10, 5))

    plt.bar(hours, requests)

    plt.xlabel("Hour")
    plt.ylabel("Requests")
    plt.title("Requests per Hour")

    plt.xticks(hours)
    plt.grid(axis="y")

    plt.show()