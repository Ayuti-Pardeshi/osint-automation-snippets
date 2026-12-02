# MAC Address Vendor Lookup

A lightweight Python script to identify the hardware manufacturer of a device using its MAC address.

## Prerequisites
* Python 3.8 or higher

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd mac-address-lookup
   ```

2. **Create and activate a virtual environment (Windows CMD):**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies** *(if using the offline library)*:
   ```cmd
   pip install mac-vendor-lookup
   ```

## Usage
Run the script from your terminal and enter a MAC address when prompted:
```cmd
python maclookup.py
```

**Example:**
```text
Enter a MAC address (e.g., 44:38:39:ff:ef:57): d8:5e:d3:06:e5:7b
Manufacturer: GIGA-BYTE TECHNOLOGY CO.,LTD.
```
