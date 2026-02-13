from queue import Queue
import requests
from threading import Thread, Lock

# Queue - to store all tasks (subdomain) (A multithread proof storage) 
q = Queue()
# Lock - to counter race condition
list_lock = Lock()
# Just a list to store discovered subdomains
discovered_subdomians = []

# The worker function
def scan_subdomain(domain):
    global q

    while True:
        # Gets a new task
        subdomain = q.get()

        # Construct a URL
        url = f"https://{subdomain}.{domain}"

        try:
            # Requests the URL
            requests.get(url, timeout=3)
        except requests.exceptions.ConnectionError:
            # If no URL found -> pass
            pass
        else:
            # Prints the discovered subdomain
            print(f"[+] Discovered Subdomain: {url}")
            # Only 1 thread can append at a time
            # The with block automatically acquires and releases the lock
            with list_lock:
                discovered_subdomians.append(url)

        # States that the task is done
        q.task_done()


# The main function
def main(domain, no_of_threads, subdomains):
    global q

    # Appends all the tasks to the queue
    for subdomain in subdomains:
        q.put(subdomain)

    # Run all threads
    for i in range(no_of_threads):
        worker = Thread(target=scan_subdomain, args=(domain,))
        worker.daemon = True
        worker.start()

if __name__ == "__main__":
    import argparse

    # Setting up the argument parser
    parser = argparse.ArgumentParser(description="A faster subdomain brute forcer using python threading")
    parser.add_argument("domain", help="Domain name to scan subdomains of. (without protocol ex. http:// or https://)")
    parser.add_argument("-t", "--threads", help="No. of threads to run. (default = 10)", default=10, type=int)
    parser.add_argument("-l", "--word-list", help="File that consist list of subdomains line by line. (default = subdomains.txt)", default="subdomains.txt")
    parser.add_argument("-o", "--output-file", help="Output file to write discovered subdomains. (default = discovered_subdomains.txt)", default="discovered_subdomains.txt")

    # Parsing the args
    args = parser.parse_args()

    domain = args.domain
    no_of_threads = args.threads
    word_list = args.word_list
    output_file = args.output_file

    # Running the main function on the word_list (default = subdomains.txt)
    with open(word_list) as f:
        main(domain, no_of_threads, f.read().splitlines())

    # Joins when all task is done  
    q.join()

    # Writing all the discovered_subdomains from the list to the output_file 
    with open(output_file, "w") as f:
        for subdomain in discovered_subdomians:
            print(subdomain, file=f)