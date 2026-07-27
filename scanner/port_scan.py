import nmap


def scan_ports(target):

    scanner = nmap.PortScanner(
        nmap_search_path=(
            r"C:\Program Files (x86)\Nmap\nmap.exe",
        )
    )


    print("\n[+] Scanning target:", target)


    scanner.scan(
        target,
        "1-1024"
    )


    for host in scanner.all_hosts():

        print("\n===================")
        print("Host:", host)
        print("State:", scanner[host].state())


        for protocol in scanner[host].all_protocols():

            print("\nProtocol:", protocol)


            ports = scanner[host][protocol].keys()


            for port in ports:

                service = scanner[host][protocol][port]["name"]

                print(
                    f"""
Port    : {port}
Service : {service}
Status  : Open
"""
                )





if __name__ == "__main__":

    target = input(
        "Enter IP address to scan: "
    )


    scan_ports(target)