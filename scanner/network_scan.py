import nmap


scanner = nmap.PortScanner(
    nmap_search_path=("C:\\Program Files (x86)\\Nmap\\nmap.exe",)
)


target = input("Enter target IP address: ")

print("\nScanning", target, "...\n")


scanner.scan(target, '1-1024')


for host in scanner.all_hosts():

    print("Host:", host)
    print("State:", scanner[host].state())


    for protocol in scanner[host].all_protocols():

        print("Protocol:", protocol)

        ports = scanner[host][protocol].keys()

        for port in ports:
            state = scanner[host][protocol][port]['state']
            print("Port:", port, "-", state)