import ipinfo
import sys

try:
    # Getting the IP from command-line arguments 
    ip_address = sys.argv[1]
except IndexError:
    # If no IP given
    ip_address = None

# IPInfo user access token (authorization)
access_token = "c9397ccc65e4ad"

# Get handler using token
handler = ipinfo.getHandler(access_token)

# Getting details using the handler
details = handler.getDetails(ip_address)

for key, value in details.all.items():
    print(f"{key}: {value}")