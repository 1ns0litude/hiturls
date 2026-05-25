import argparse
import os
import re
from urllib.parse import urlparse
import requests

# Configuration
PROXY_URL = "http://127.0.0.1:13371"
PROXIES = {"http": PROXY_URL, "https": PROXY_URL}

# Custom User-Agent Header
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:147.0) Gecko/20100101 Firefox/147.0"
}

# Regex to extract URLs from standard markdown format [text](url) or raw URLs
URL_PATTERN = re.compile(r"https?://[^\s\)\?#]+")


def parse_arguments():
    # arguments for the program
    parser = argparse.ArgumentParser(
        description="Extract and send URLs from a Markdown file through Caido."
    )
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="Path to the markdown file containing the URLs",
    )
    parser.add_argument(
        "--post",
        action="store_true",
        help="Perform POST requests to URLs"

    )
    return parser.parse_args()


def extract_urls(file_path):
    #Reads a file and extracts all valid URLs.
    if not os.path.exists(file_path):
        print(f"[-] Error: File '{file_path}' not found.")
        return []

    urls = set()
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            matches = URL_PATTERN.findall(line)
            for url in matches:
                parsed = urlparse(url)
                if parsed.scheme in ["http", "https"] and parsed.netloc:
                    urls.add(url)
    return list(urls)


def send_requests(urls):
    #Sends GET requests through the proxy.
    if not urls:
        print("[-] No URLs found...")
        return

    print(f"[*] Found {len(urls)} URLs. Sending through proxy {PROXY_URL}...")
    requests.packages.urllib3.disable_warnings()

    for url in urls:
        try:
            response = requests.get(
                url, proxies=PROXIES, headers=HEADERS, verify=False, timeout=10
            )
            print(f"[+] Sent: {url} -> Status: {response.status_code}")
        except requests.exceptions.ProxyError:
            print(f"[-] Proxy Error: Is Caido running on {PROXY_URL}?")
            break
        except requests.exceptions.RequestException as e:
            print(f"[-] Failed: {url} -> Error: {e}")
    
def send_post_requests(urls):
    #Sends GET requests through the proxy.
    if not urls:
        print("[-] No URLs found to process.")
        return

    print(f"[*] Found {len(urls)} URLs. Sending through proxy {PROXY_URL}...")
    requests.packages.urllib3.disable_warnings()

    for url in urls:
        try:
            response = requests.post(
                url, proxies=PROXIES, headers=HEADERS, verify=False, timeout=10
            )
            print(f"[+] Sent: {url} -> Status: {response.status_code}")
        except requests.exceptions.ProxyError:
            print(f"[-] Proxy Error: Is Caido running on {PROXY_URL}?")
            break
        except requests.exceptions.RequestException as e:
            print(f"[-] Failed: {url} -> Error: {e}")



if __name__ == "__main__":
    args = parse_arguments()
    if args.post:
        discovered_urls = extract_urls(args.file)
        send_post_requests(discovered_urls)
    else:    
        discovered_urls = extract_urls(args.file)
        send_requests(discovered_urls)
        

