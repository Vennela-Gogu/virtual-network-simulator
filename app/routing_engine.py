import json
import ipaddress

class RoutingEngine:
    def __init__(self, config_path="config/routes.json"):
        with open(config_path) as f:
            self.routes = json.load(f)

    def find_route(self, destination_ip):
        best_match = None
        best_prefix = -1

        ip = ipaddress.ip_address(destination_ip)

        for route in self.routes:
            network = ipaddress.ip_network(route["destination"])
            if ip in network:
                if network.prefixlen > best_prefix:
                    best_match = route
                    best_prefix = network.prefixlen

        return best_match