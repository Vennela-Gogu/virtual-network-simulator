from fastapi import FastAPI
from app.dns_resolver import DNSResolver
from app.routing_engine import RoutingEngine
from app.firewall import Firewall

app = FastAPI(title="Virtual Network Simulator")

dns_resolver = DNSResolver()
routing_engine = RoutingEngine()
firewall = Firewall()


@app.post("/trace")
def trace_packet(packet: dict):
    trace = []

    # ---- DNS RESOLUTION ----
    destination = packet.get("destination")

    if not destination.replace(".", "").isdigit():
        ip, action = dns_resolver.resolve(destination)
        trace.append({
            "location": "DNS Resolver",
            "action": action
        })

        if ip is None:
            return trace

        packet["destination_ip"] = ip
    else:
        packet["destination_ip"] = destination

    # ---- ROUTING ----
    ttl = packet.get("ttl", 0)
    destination_ip = packet.get("destination_ip")

    route = routing_engine.find_route(destination_ip)

    if not route:
        trace.append({
            "location": "Router",
            "action": "No route to host"
        })
        return trace

    ttl -= 1
    packet["ttl"] = ttl

    trace.append({
        "location": "Router",
        "action": f"Forwarded to {route['gateway']} via {route['interface']}"
    })

    if ttl <= 0:
        trace.append({
            "location": "Router",
            "action": "Time to Live exceeded"
        })
        return trace

    # ---- FIREWALL ----
    action, rule_id = firewall.check(packet)

    if action == "deny":
        trace.append({
            "location": "Firewall",
            "action": f"Blocked by rule #{rule_id}"
        })
        return trace

    trace.append({
        "location": "Firewall",
        "action": f"Allowed by rule #{rule_id}" if rule_id else "Allowed (default)"
    })

    return trace