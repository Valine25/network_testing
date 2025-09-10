import os
import socket
import csv

# List of hosts (websites/servers) to test
hosts = ["google.com", "leetcode.com", "github.com"]
ports = [80, 443]

results = [] 

# Function to ping a host (check if reachable)
def ping_host(host):
    response = os.system(f"ping -n 1 {host} >nul 2>&1")
    return response == 0

# Function to check if a port is open
def check_port(host, port):
    try:
        sock = socket.create_connection((host, port), timeout=2)
        sock.close()
        return True
    except:
        return False

# Run tests for all hosts and ports
for host in hosts:
    if ping_host(host):
        host_status = "Reachable" 
    else:
        host_status ="Unreachable"

    for port in ports:
        if check_port(host, port):
            port_status = "Open" 
        else:
            port_status="Closed"
        results.append([host, host_status, port, port_status])

# Save results into a CSV file
with open("network_test_results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Host", "Ping Status", "Port", "Port Status"])
    writer.writerows(results)

print("✅ Network test completed. Results saved in network_test_results.csv")
