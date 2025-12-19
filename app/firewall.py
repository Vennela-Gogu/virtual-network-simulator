import json

class Firewall:
    def __init__(self, config_path="config/firewall.json"):
        with open(config_path) as f:
            self.rules = json.load(f)

    def check(self, packet):
        for rule in self.rules:
            if (
                rule["protocol"] == packet.get("protocol")
                and rule["destination_port"] == packet.get("destination_port")
            ):
                return rule["action"], rule["rule_id"]

        return "allow", None