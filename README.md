# 🛡️ NetGuard Pro

NetGuard Pro is a modern Python-based network security scanner designed to help identify devices, detect open ports, discover running services, analyse security risks, and generate professional scan reports through an intuitive graphical interface.

---

## ✨ Features

- 🔍 Host Port Scanning
- 🌐 Network Discovery
- 📡 Service & Version Detection
- 🛡️ Security Risk Analysis
- 📄 PDF Report Generation
- 💾 SQLite Scan History
- 🗺️ Network Topology Visualization
- 📊 Dashboard Statistics
- ⚡ Multi-threaded Scanning
- 🌙 Modern CustomTkinter Interface

---

## 📸 Screenshots

### Host Scan
![Host Scan](screenshots/scan-host.png)

### Scan Results
![Scan Results](screenshots/scan-results.png)

### Scan History
![Scan History](screenshots/scan-history.png)

### PDF Report
![PDF Report](screenshots/pdf-report.png)

### Network Discovery
![Network Discovery](screenshots/network-discovery.png)

### Network Topology
![Network Topology](screenshots/network-topology.png)

---

## 🛠 Built With

- Python 3
- CustomTkinter
- Nmap
- python-nmap
- SQLite
- ReportLab
- NetworkX
- Matplotlib
- GetMAC

---

## 📂 Project Structure

```text
NetGuard-Pro/
│
├── main.py
├── scanner_gui.py
├── database.py
├── network_map.py
├── report.py
├── risk_check.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/NetGuard-Pro.git
```

Enter the project folder:

```bash
cd NetGuard-Pro
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install **Nmap**:

https://nmap.org/download.html

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

---

## 🔍 Capabilities

### Host Scanner

- Detect open ports
- Identify running services
- Detect service versions
- Security risk assessment

### Network Discovery

- Discover active devices
- Display IP addresses
- Display MAC addresses
- Generate network topology

### Reports

- PDF export
- SQLite scan history

### Dashboard

- Total devices
- Open ports
- High risk
- Medium risk
- Low risk

---

## 📦 Requirements

- Python 3.10 or newer
- Nmap

Install all Python packages:

```bash
pip install -r requirements.txt
```

---

## 🔮 Future Improvements

- Operating system detection
- CVE vulnerability detection
- Excel export
- Email reports
- Multi-host scanning
- Real-time monitoring

---

## 👨‍💻 Author

**Mohammed Khalid Abusafieh**

GitHub: https://github.com/MohammedAbusafieh

---

## 📜 License

This project is licensed under the MIT License.