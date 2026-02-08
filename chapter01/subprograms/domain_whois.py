import  whois
from domain_validator import is_registered

domain_name = "google.com"

if is_registered(domain_name):
    whois_info = whois.whois(domain_name)

    # Print the registrar
    print(f"Domain registrar: {whois_info.registrar}")

    # Print the WHOIS server
    print(f"WHOIS server: {whois_info.whois_server}")

    # Get the creation time
    print(f"Domain creation date: {whois_info.creation_date}")

    # Get expiration date
    print(f"Expiration date: {whois_info.expiration_date}")

    # Print all info
    print(whois_info)