from collections import Counter
class LogStats:
    def __init__(self):
        self.total_logs = 0
        self.total_errors = 0
        self.unique_ips = set()
        self.endpoints = Counter()
        self.requests_per_hour = Counter()
    
    def process_entry(self, entry):
        self.total_logs += 1
        self.unique_ips.add(entry.ip)
        self.endpoints[entry.url] += 1

        if entry.is_error():
            self.total_errors += 1

        hour = entry.timestamp.hour
        self.requests_per_hour[hour] += 1

    def top_endpoints(self, n=10):
        return self.endpoints.most_common(n)

    @property
    def unique_ip_count(self):
        return len(self.unique_ips)

    def error_percentage(self):
        if self.total_logs == 0:
            return 0

        return (self.total_errors / self.total_logs) * 100

    def requests_by_hour(self):
        return {
            hour: self.requests_per_hour.get(hour, 0)
            for hour in range(24)
        }