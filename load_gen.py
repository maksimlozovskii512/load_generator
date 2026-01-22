import argparse
import requests
from concurrent.futures import ThreadPoolExecutor

def send_request(url):
    r = requests.get(url)
    print(r.status_code)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-u", "--url",
        default="http://127.0.0.1:50667/",
        help="Target URL"
    )
    parser.add_argument(
        "-c", "--concurrency",
        type=int,
        default=10,
        help="Number of concurrent workers"
    )
    args = parser.parse_args()

    with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
        while True:
            executor.submit(send_request, args.url)

if __name__ == "__main__":
    main()
