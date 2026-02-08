import requests

# The domain to scan for subdomains
domain = "google.com"

with open("subdomains.txt") as f:
    # Read all content
    content = f.read()
    # Split by new lines
    subdomains = content.splitlines()

discovered_subdomains = []

for subdomain in subdomains:
    # Construct the URL
    url = f"https://{subdomain}.{domain}"

    try:
        # If this raises an error, it means that the subdomain does not exist
        requests.get(url, timeout=2) 
    except requests.ConnectionError:
        # If the subdomain does not exist, pass (do nothing)
        pass
    else:
        print(f"[+] Discovered domain: {url}")
        # Append the discovered subdomain to our list
        discovered_subdomains.append(url)

with open("discovered_subdomains.txt", "w") as f:
    for subdomain in discovered_subdomains:
        print(subdomain, file=f)