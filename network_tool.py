import os
import socket
import subprocess
import platform
import time


def ping_host(host):
    print(f"\n[+] Pinging {host}...\n")

    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "4", host]

    try:
        result = subprocess.run(command, capture_output=True, text=True)
        print(result.stdout)
    except Exception as e:
        print(f"Error: {e}")


def dns_lookup(host):
    print(f"\n[+] Performing DNS Lookup for {host}...\n")

    try:
        ip = socket.gethostbyname(host)
        print(f"IP Address: {ip}")
    except socket.gaierror:
        print("DNS lookup failed")


def reverse_dns(ip):
    print(f"\n[+] Reverse DNS Lookup for {ip}...\n")

    try:
        host = socket.gethostbyaddr(ip)
        print(f"Hostname: {host[0]}")
    except:
        print("Reverse DNS failed")


def measure_latency(host):
    print(f"\n[+] Measuring latency to {host}...\n")

    try:
        start = time.time()
        socket.create_connection((host, 80), timeout=5)
        end = time.time()
        latency = (end - start) * 1000
        print(f"Latency: {latency:.2f} ms")
    except:
        print("Connection failed")


def traceroute(host):
    print(f"\n[+] Running Traceroute...\n")

    command = "tracert" if platform.system().lower() == "windows" else "traceroute"

    try:
        result = subprocess.run([command, host], capture_output=True, text=True)
        print(result.stdout)
    except:
        print("Traceroute failed")


def menu():
    while True:
        print("\n===== Network Diagnostic Tool =====")
        print("1. Ping Host")
        print("2. DNS Lookup")
        print("3. Reverse DNS")
        print("4. Measure Latency")
        print("5. Traceroute")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            host = input("Enter hostname: ")
            ping_host(host)

        elif choice == "2":
            host = input("Enter hostname: ")
            dns_lookup(host)

        elif choice == "3":
            ip = input("Enter IP address: ")
            reverse_dns(ip)

        elif choice == "4":
            host = input("Enter hostname: ")
            measure_latency(host)

        elif choice == "5":
            host = input("Enter hostname: ")
            traceroute(host)

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()