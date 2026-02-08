import argparse
import requests
import whois

def is_registered(domain):
    """
    Docstring for is_registered
    : param domain : Description 
    A function that returns a boolean
    indicating whether a domain is registered
    """

    try:
        w = whois.whois(domain)
    except Exception:
        return False
    else:
        return bool(w.domain_name)
    
def get_discovered_subdomains(domain, subdomain_list, timeout=2):
    discovered_subdomains = []
    
    for subdomain in subdomain_list:
        url = f"https://{subdomain}.{domain}"

        try:
            requests.get(url, timeout=timeout)
        except requests.exceptions.ConnectionError:
            pass
        else:
            print("[+] Discovered Subdomain:", url)
            discovered_subdomains.append(url)

    return discovered_subdomains

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Domain name information extractor, uses WHOIS db and scans for subdomains")

    parser.add_argument("domain", help="The domain name without http(s)")
    parser.add_argument("-t", "--timeout", type=int, default=2, help="The timeout in seconds for prompting the connection, default is 2")
    parser.add_argument("-s", "--subdomains", default="subdomains.txt", help="The file path that contains the subdomains to scan, default is subdomains.txt")
    parser.add_argument("-o", "--output", help="The output file path resulting the discovered subdomains, default is {domain}-subdomains.txt")

    args = parser.parse_args()

    if is_registered(args.domain):
        whois_info = whois.whois(args.domain)

        print("Domain registrar:", whois_info.registrar)
        print("WHOIS server:", whois_info.whois_server)
        print("Domain creation date:", whois_info.creation_date)
        print("Expiration date:", whois_info.expiration_date)
        print(whois_info)

        print("="*50, "Scanning subdomains", "="*50)

        with open(args.subdomains) as f:
            content = f.read()
            subdomains = content.splitlines()

        discovered_subdomains = get_discovered_subdomains(args.domain, subdomains)

        discovered_subdomains_file = f"{args.domain}-subdomains.txt"

        with open(discovered_subdomains_file, "w") as f:
            for subdomain in discovered_subdomains:
                print(subdomain, file=f)