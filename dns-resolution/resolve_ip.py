import dns.resolver
import dns.reversename


def dns_domain_lookup(domain: str) -> None:
    """Performs forward DNS record enumeration and reverse PTR lookup for a domain."""
    print(f"\n=== DNS Records for {domain} ===")
    resolved_ipv4 = None

    # 1. Forward DNS Lookup (A, AAAA, MX, NS)
    for record_type in ["A", "AAAA", "MX", "NS"]:
        print(f"\n[{record_type} Records]")
        try:
            answers = dns.resolver.resolve(domain, record_type)
            for answer in answers:
                print(f"  -> {answer}")
                if record_type == "A" and resolved_ipv4 is None:
                    resolved_ipv4 = str(answer)
        except Exception as e:
            print(f"  -> Unable to retrieve {record_type} records: {e}")

    # 2. Reverse DNS Lookup (PTR) using the first resolved IPv4 address
    if resolved_ipv4:
        print(f"\n=== Reverse DNS (PTR) for {resolved_ipv4} ===")
        try:
            rev_name = dns.reversename.from_address(resolved_ipv4)
            ptr_answers = dns.resolver.resolve(rev_name, "PTR")
            for record in ptr_answers:
                print(f"  -> {record}")
        except Exception as e:
            print(f"  -> No PTR record found: {e}")


if __name__ == "__main__":
    target_domain = input("Enter a domain (press Enter for google.com): ").strip()
    if not target_domain:
        target_domain = "google.com"

    dns_domain_lookup(target_domain)



