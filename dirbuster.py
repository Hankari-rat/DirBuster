import requests
import argparse
import threading
from queue import Queue

def worker(url_queue, results_queue):
    while not url_queue.empty():
        url = url_queue.get()
        try:
            response = requests.head(url, timeout=5, allow_redirects=True)
            if response.status_code != 404:
                result = {'url': url, 'status_code': response.status_code, 'size': response.headers.get('Content-Length', 'N/A')}
                results_queue.put(result)
        except requests.RequestException as e:
            pass
        
        url_queue.task_done()
    
    
def main():
    parser = argparse.ArgumentParser(description="Directory and File scanner")
    parser.add_argument("-u", "--url", required=True, help="Base URL to scan")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to wordlist file")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Number of threads to use")
    args = parser.parse_args()
    
    base_url = args.url.rstrip('/')
    wordlist_path = args.wordlist
    threads_nr = args.threads
    print(f"Loading wordlist from {wordlist_path}...")
    
    url_queue = Queue()
    
    try:
        with open(wordlist_path, 'r') as f:
            for line in f:
                path = line.strip()
                if path:
                    full_url = f"{base_url}/{path}"
                    url_queue.put(full_url)
    except FileNotFoundError:
        print(f'Wordlist file not found: {wordlist_path}')
    
    results_queue = Queue()
    
    for _ in range(threads_nr):
        t = threading.Thread(target=worker, args=(url_queue,results_queue))
        t.daemon = True
        t.start()
        
    url_queue.join()
    
    found_results = []
    
    while not results_queue.empty():
        found_results.append(results_queue.get())

    if found_results:
        for result in sorted(found_results, key=lambda x:x['url']):
            print(f"[+] {result['url']} (CODE:{result['status_code']})|SIZE:{result['size']}")
    else:
        print("No directories or files found.")

if __name__ == "__main__":
    main()