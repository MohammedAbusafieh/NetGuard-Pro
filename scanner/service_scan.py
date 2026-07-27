import nmap


scanner = nmap.PortScanner(
    nmap_search_path=
    ("C:\\Program Files (x86)\\Nmap\\nmap.exe",)
)


def service_scan(ip):

    scanner.scan(
        ip,
        arguments="-sV"
    )


    result=[]


    for host in scanner.all_hosts():

        for proto in scanner[host].all_protocols():

            for port in scanner[host][proto]:

                service = scanner[host][proto][port]


                result.append(
                    {
                    "port":port,
                    "service":service.get("name"),
                    "version":service.get("version")
                    }
                )


    return result