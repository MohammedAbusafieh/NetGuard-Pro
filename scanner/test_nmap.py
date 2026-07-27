import nmap


scanner = nmap.PortScanner(
    nmap_search_path=("C:\\Program Files (x86)\\Nmap\\nmap.exe",)
)


print("Nmap is connected successfully!")