# 🌐 Python Networking, Packet Crafting & Web Scraping Labs

A hands-on collection of Python scripts covering **IP addressing & subnetting**, **DNS resolution**, **raw packet crafting**, and **HTML web scraping**.

## ⚠️ Disclaimer
The packet crafting and web scraping scripts in this repository are strictly for **educational purposes and authorized testing**. Only send raw packets to networks you own or have explicit permission to test, and always respect website `robots.txt` policies and rate limits.

---

## 📂 Repository Contents

### 1. IP Addressing & Subnetting (`01_ipaddress_basics/`)
Built with Python's standard `ipaddress` module (zero external dependencies):
- **`ip_inspector.py`** — Identifies IPv4/IPv6 version, private IP ranges, and loopback status.
- **`subnet_calculator.py`** — Calculates network address, broadcast address, subnet mask, and total available addresses for a CIDR block.
- **`subnet_membership.py`** — Verifies whether a specific IP address falls inside a target subnet.

### 2. DNS Lookups & Enumeration (`02_dns_lookups/`)
Built with `dnspython`:
- **`dns_lookup_tool.py`** — Queries `A`, `AAAA`, `MX`, and `NS` records for any domain and automatically performs a Reverse DNS (`PTR`) lookup on its resolved IPv4 address.

### 3. Packet Crafting (`03_packet_crafting/`)
Built with `Scapy`:
- **`icmp_packet_sender.py`** — Crafts an IPv4/ICMP echo request packet, transmits it over the network, and displays the decoded reply.

### 4. Web Scraping (`04_web_scraping/`)
Built with `requests` and `BeautifulSoup4`:
- **`wikipedia_scraper.py`** — Fetches a Wikipedia article using a custom `User-Agent` header and extracts the page title, opening paragraph, and internal `/wiki/` hyperlinks.

---

## 🛠️ Prerequisites & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd python-net-web-labs
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Windows users: Install [Npcap](https://npcap.com) before running the Scapy packet sender.)*

---

## 💻 Usage

```bash
# IP & Subnet scripts
python3 01_ipaddress_basics/ip_inspector.py
python3 01_ipaddress_basics/subnet_calculator.py
python3 01_ipaddress_basics/subnet_membership.py

# Unified DNS Lookup script
python3 02_dns_lookups/dns_lookup_tool.py

# Scapy Packet Sender (requires root / Administrator privileges)
sudo python3 03_packet_crafting/icmp_packet_sender.py

# Wikipedia Scraper
python3 04_web_scraping/wikipedia_scraper.py
```

---
