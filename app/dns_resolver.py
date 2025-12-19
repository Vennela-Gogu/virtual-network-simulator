import json

class DNSResolver:
    def __init__(self, config_path="config/dns.json"):
        with open(config_path) as f:
            self.records = json.load(f)

    def resolve(self, hostname):
        if hostname not in self.records:
            return None, f"NXDOMAIN: {hostname} not found"

        record = self.records[hostname]

        if record["type"] == "A":
            return record["value"], f"Resolved {hostname} to {record['value']}"

        if record["type"] == "CNAME":
            target = record["value"]
            if target in self.records and self.records[target]["type"] == "A":
                return self.records[target]["value"], f"Resolved {hostname} to {self.records[target]['value']} via CNAME"
            else:
                return None, f"NXDOMAIN: {target} not found"

        return None, "Unsupported DNS record"