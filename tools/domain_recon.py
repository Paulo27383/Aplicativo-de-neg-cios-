#!/usr/bin/env python3
"""Consulta passiva DNS e RDAP de um domínio, sem varrimento de portas."""
import json
import socket
import sys
import urllib.request
import urllib.error

def main():
    if len(sys.argv) != 2:
        print(f"Uso: python {sys.argv[0]} <dominio>")
        return 2
    domain = sys.argv[1].strip().lower().rstrip(".")
    if not domain or any(x in domain for x in ("/", "://", " ")):
        print("Indica apenas um domínio, por exemplo example.com.")
        return 2
    print(f"Domínio: {domain}")
    try:
        ips = sorted({x[4][0] for x in socket.getaddrinfo(domain, None)})
        print("DNS A/AAAA:")
        for ip in ips:
            print(f"  {ip}")
    except socket.gaierror as exc:
        print(f"DNS indisponível: {exc}")
    req = urllib.request.Request(
        f"https://rdap.org/domain/{domain}",
        headers={"User-Agent": "WyzenCyberLab/1.0"}
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            data = json.loads(response.read().decode("utf-8", "replace"))
        print("\nRDAP:")
        print("Nome:", data.get("ldhName", domain))
        print("Estado:", ", ".join(data.get("status", [])) or "não indicado")
        for event in data.get("events", []):
            if event.get("eventAction") in ("registration", "expiration", "last changed"):
                print(event.get("eventAction") + ":", event.get("eventDate", ""))
        ns = [n.get("ldhName") for n in data.get("nameservers", []) if n.get("ldhName")]
        if ns:
            print("Nameservers:", ", ".join(ns))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print("RDAP indisponível:", exc)
    print("\nConsulta passiva concluída; os dados podem estar incompletos.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
