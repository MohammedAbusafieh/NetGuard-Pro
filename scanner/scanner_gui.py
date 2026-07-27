# ============================================
# PART 1
# REPLACE EVERYTHING FROM THE TOP OF THE FILE
# UNTIL "# OUTPUT"
# ============================================

import customtkinter as ctk
import threading
import nmap
from datetime import datetime
from tkinter import messagebox
from getmac import get_mac_address

from risk_check import check_risk
from database import save_scan, get_history
from report import create_report
from network_map import draw_network

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

scanner = nmap.PortScanner(
    nmap_search_path=("C:\\Program Files (x86)\\Nmap\\nmap.exe",)
)

window = ctk.CTk()
window.title("🛡 NetGuard Pro")
window.geometry("1400x850")
window.minsize(1200,700)

devices_found=0
ports_found=0
high_risk=0
medium_risk=0
low_risk=0

# ================= MAIN =================

main=ctk.CTkFrame(window)
main.pack(fill="both",expand=True)

# ================= SIDEBAR =================

sidebar=ctk.CTkFrame(main,width=220,corner_radius=0)
sidebar.pack(side="left",fill="y")

logo=ctk.CTkLabel(
    sidebar,
    text="🛡\nNetGuard\nPRO",
    font=("Arial",30,"bold")
)
logo.pack(pady=30)

# ================= CONTENT =================

content=ctk.CTkFrame(main)
content.pack(side="left",fill="both",expand=True)

# ================= HEADER =================

header=ctk.CTkFrame(content,height=70)
header.pack(fill="x",padx=15,pady=15)

title=ctk.CTkLabel(
    header,
    text="Network Security Scanner",
    font=("Arial",26,"bold")
)
title.pack(side="left",padx=20)

status_label=ctk.CTkLabel(
    header,
    text="🟢 Ready",
    font=("Arial",15)
)
status_label.pack(side="right",padx=20)

# ================= DASHBOARD =================

dashboard=ctk.CTkFrame(content)
dashboard.pack(fill="x",padx=15)

devices_card=ctk.CTkLabel(
    dashboard,
    text="Devices\n0",
    width=150,
    height=80,
    font=("Arial",18)
)
devices_card.pack(side="left",padx=8,pady=10)

ports_card=ctk.CTkLabel(
    dashboard,
    text="Open Ports\n0",
    width=150,
    height=80,
    font=("Arial",18)
)
ports_card.pack(side="left",padx=8)

high_card=ctk.CTkLabel(
    dashboard,
    text="High Risk\n0",
    width=150,
    height=80,
    font=("Arial",18)
)
high_card.pack(side="left",padx=8)

medium_card=ctk.CTkLabel(
    dashboard,
    text="Medium Risk\n0",
    width=150,
    height=80,
    font=("Arial",18)
)
medium_card.pack(side="left",padx=8)

low_card=ctk.CTkLabel(
    dashboard,
    text="Low Risk\n0",
    width=150,
    height=80,
    font=("Arial",18)
)
low_card.pack(side="left",padx=8)

# ================= TARGET =================

target_frame=ctk.CTkFrame(content)
target_frame.pack(fill="x",padx=15,pady=10)

ctk.CTkLabel(
    target_frame,
    text="Target IP"
).pack(side="left",padx=10)

ip_entry=ctk.CTkEntry(
    target_frame,
    width=350
)
ip_entry.insert(0,"192.168.1.1")
ip_entry.pack(side="left",padx=10)

progress=ctk.CTkProgressBar(
    target_frame,
    width=250
)
progress.pack(side="right",padx=20)
progress.set(0)

# ================= OUTPUT =================

output=ctk.CTkTextbox(
    content,
    font=("Consolas",13)
)
output.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)
# ============================================
# PART 2
# REPLACE EVERYTHING AFTER THE OUTPUT SECTION
# UNTIL "# PORT SCAN"
# ============================================

# ================= DASHBOARD =================

def update_dashboard():

    devices_card.configure(
        text=f"Devices\n{devices_found}"
    )

    ports_card.configure(
        text=f"Open Ports\n{ports_found}"
    )

    high_card.configure(
        text=f"High Risk\n{high_risk}"
    )

    medium_card.configure(
        text=f"Medium Risk\n{medium_risk}"
    )

    low_card.configure(
        text=f"Low Risk\n{low_risk}"
    )


# ================= STATUS =================

def set_status(text):
    status_label.configure(text=text)


# ================= CLEAR =================

def clear_output():
    output.delete("1.0", "end")


# ================= EXPORT PDF =================

def export_pdf():

    filename = create_report()

    output.insert(
        "end",
        f"\n✅ PDF Exported Successfully\n\n{filename}\n\n"
    )

    set_status("📄 PDF Exported")


# ================= HISTORY =================

def show_history():

    clear_output()

    output.insert(
        "end",
        "========== SCAN HISTORY ==========\n\n"
    )

    history = get_history()

    if not history:

        output.insert(
            "end",
            "No history found.\n"
        )

        return

    for row in history:

        output.insert(
            "end",
            f"""
ID        : {row[0]}
IP        : {row[1]}
Hostname  : {row[2]}
MAC       : {row[3]}
Port      : {row[4]}
Service   : {row[5]}
Product   : {row[6]}
Version   : {row[7]}
Status    : {row[8]}
Risk      : {row[9]}
Scan Type : {row[10]}
Date      : {row[11]}

--------------------------------------------

"""
        )

    set_status("📜 History Loaded")


# ================= DISCOVER DEVICES =================

def discover_devices():

    global devices_found

    devices = []

    clear_output()

    progress.set(0)

    set_status("🌐 Discovering Network")

    output.insert(
        "end",
        "Scanning local network...\n\n"
    )

    try:

        scanner.scan(
            hosts="192.168.1.0/24",
            arguments="-sn"
        )

        progress.set(.35)

        for host in scanner.all_hosts():

            devices.append(host)

            hostname = scanner[host].hostname()

            mac = get_mac_address(ip=host)

            state = scanner[host].state()

            output.insert(
                "end",
                f"""
══════════════════════════════════════

🖥 Device

IP Address : {host}

Hostname   : {hostname if hostname else 'Unknown'}

MAC Address: {mac if mac else 'Unknown'}

Status     : {state}

══════════════════════════════════════

"""
            )

        devices_found = len(devices)

        update_dashboard()

        progress.set(.90)

        draw_network(devices)

        progress.set(1)

        set_status("✅ Discovery Completed")

    except Exception as e:

        output.insert(
            "end",
            f"\nERROR\n{e}\n"
        )

        set_status("❌ Discovery Failed")


# ============================================
# PORT SCAN
# ============================================
def start_scan():

    global ports_found
    global high_risk
    global medium_risk
    global low_risk

    ports_found = 0
    high_risk = 0
    medium_risk = 0
    low_risk = 0

    target = ip_entry.get().strip()

    if target == "":
        messagebox.showerror(
            "Error",
            "Please enter an IP Address."
        )
        return

    clear_output()

    progress.set(0)

    set_status(f"🔍 Scanning {target}")

    output.insert(
        "end",
        f"""
══════════════════════════════════════

TARGET
{target}

STARTED
{datetime.now().strftime("%d/%m/%Y %H:%M:%S")}

══════════════════════════════════════

"""
    )

    try:

        scanner.scan(
            hosts=target,
            arguments="-sV"
        )

        progress.set(.25)
        for host in scanner.all_hosts():

            hostname = scanner[host].hostname()
            mac = get_mac_address(ip=host)

            output.insert(
                "end",
                f"""
══════════════════════════════════════

🌐 HOST
{host}

🏷 HOSTNAME
{hostname if hostname else "Unknown"}

🔗 MAC ADDRESS
{mac if mac else "Unknown"}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"""
            )

            open_ports = []

            for protocol in scanner[host].all_protocols():

                for port in sorted(scanner[host][protocol]):

                    service = scanner[host][protocol][port]

                    state = service.get("state", "")
                    name = service.get("name", "Unknown")
                    product = service.get("product", "Unknown")
                    version = service.get("version", "Unknown")

                    if state == "open":
                        open_ports.append(port)

            risk, reason = check_risk(open_ports)

            if risk == "HIGH":
                high_risk += 1
                risk_icon = "🔴"

            elif risk == "MEDIUM":
                medium_risk += 1
                risk_icon = "🟠"

            else:
                low_risk += 1
                risk_icon = "🟢"
                for protocol in scanner[host].all_protocols():

                 for port in sorted(scanner[host][protocol]):

                    service = scanner[host][protocol][port]

                    state = service.get("state", "")
                    name = service.get("name", "Unknown")
                    product = service.get("product", "Unknown")
                    version = service.get("version", "Unknown")

                    if state != "open":
                        continue

                    ports_found += 1

                    save_scan(
                        ip=host,
                        hostname=hostname if hostname else "Unknown",
                        mac=mac if mac else "Unknown",
                        port=port,
                        service=name,
                        product=product,
                        version=version,
                        status="OPEN",
                        risk=risk,
                        scan_type="Port Scan"
                    )

                    output.insert(
                        "end",
                        f"""
══════════════════════════════════════

🔓 PORT
{port}

📡 STATE
{state.upper()}

🛠 SERVICE
{name}

📦 PRODUCT
{product}

🏷 VERSION
{version}

{risk_icon} RISK
{risk}

══════════════════════════════════════

"""
                    )

            output.insert(
                "end",
                f"""
🛡 SECURITY RESULT

Risk Level : {risk}

Reason

{reason}

══════════════════════════════════════

"""
            )
        progress.set(1)

        update_dashboard()

        set_status("✅ Scan Completed")

    except Exception as e:

        output.insert(
            "end",
            f"""

❌ ERROR

{e}

"""
        )

        progress.set(0)

        set_status("❌ Scan Failed")



# ============================================
# BUTTONS
# ============================================

scan_button = ctk.CTkButton(
    sidebar,
    text="🔍 Scan Host",
    width=180,
    command=lambda: threading.Thread(
        target=start_scan,
        daemon=True
    ).start()
)
scan_button.pack(pady=8)

discover_button = ctk.CTkButton(
    sidebar,
    text="🌐 Discover Network",
    width=180,
    command=lambda: threading.Thread(
        target=discover_devices,
        daemon=True
    ).start()
)
discover_button.pack(pady=8)

history_button = ctk.CTkButton(
    sidebar,
    text="📜 Scan History",
    width=180,
    command=show_history
)
history_button.pack(pady=8)

pdf_button = ctk.CTkButton(
    sidebar,
    text="📄 Export PDF",
    width=180,
    command=export_pdf
)
pdf_button.pack(pady=8)

clear_button = ctk.CTkButton(
    sidebar,
    text="🧹 Clear Output",
    width=180,
    command=clear_output
)
clear_button.pack(pady=8)


# ============================================
# START
# ============================================

update_dashboard()

window.mainloop()