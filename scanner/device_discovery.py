import nmap


scanner = nmap.PortScanner(
    nmap_search_path=("C:\\Program Files (x86)\\Nmap\\nmap.exe",)
)


def discover_devices():

    output.delete(1.0, tk.END)

    output.insert(
        tk.END,
        "Discovering devices...\n\n"
    )

    try:

        scanner.scan(
            hosts="192.168.1.0/24",
            arguments="-sn"
        )


        output.insert(
            tk.END,
            "Devices Found:\n\n"
        )


        for host in scanner.all_hosts():

            mac = get_mac_address(ip=host)


            output.insert(
                tk.END,
                f"IP Address: {host}\n"
            )

            output.insert(
                tk.END,
                f"MAC Address: {mac}\n"
            )


            output.insert(
                tk.END,
                f"Status: {scanner[host].state()}\n"
            )


            output.insert(
                tk.END,
                "----------------------\n\n"
            )


    except Exception as e:

        output.insert(
            tk.END,
            f"Error: {e}"
        )