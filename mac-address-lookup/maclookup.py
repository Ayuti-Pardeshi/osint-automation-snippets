from mac_vendor_lookup import MacLookup, VendorNotFoundError

def lookup_mac(mac_address):
    try:
        return MacLookup().lookup(mac_address.strip())
    except VendorNotFoundError:
        return "Manufacturer not found (MAC address may be randomized or invalid)."
    except Exception as e:
        return f"Lookup failed: {e}"

if __name__ == "__main__":
    sample_mac = input("Enter a MAC address (e.g., 44:38:39:ff:ef:57): ")
    manufacturer = lookup_mac(sample_mac)
    print(f"Manufacturer: {manufacturer}")
