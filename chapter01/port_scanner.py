import socket 
from colorama import init, Fore

# Defining some colors
init()
GREEN = Fore.GREEN
RESET = Fore.RESET
GRAY = Fore.LIGHTBLACK_EX

def is_port_open(host, port):
    """Determines whether `host` has the `port` open"""
    # Creating a socket instance
    s = socket.socket()

    try:
        # Tries to  connect to host using the port
        s.connect((host, port))
        # Timeout for speed (Less accuracy)
        s.settimeout(0.2)
    except:
        # Cannot connect (Port is closed)
        return False
    else:
        # The connection was established (Port is open)
        return True
    
host = input("Enter the host: ")

for port in range(3000, 4001):
    if is_port_open(host, port):
        print(f"{GREEN}[+] {host}:{port} is open     {RESET}")
    else:
        print(f"{GRAY}[!] {host}:{port} is not open      {RESET}", end="\r")
