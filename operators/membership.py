ips = ["192.168.10.1", "192.168.10.2"]
source_ip = "192.168.10.5"

if source_ip in ips:
    print("Source IP is allowed!")
else:
    print("Source IP is not allowed!")


device_info = {
    "hostname": "Cisco_Router",
    "model": "123",
    "uptime": "5 days"
}


model_number = "455"

if model_number not in device_info:
    print("Access Granted!")
else:
    print("Access Denied!")