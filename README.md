    
# DirBuster - A Fast Directory and File Scanner

DirBuster is a multi-threaded command-line tool designed for discovering hidden directories and files on web servers. It performs a content discovery attack using a provided wordlist, making it an essential utility for web application security testing and reconnaissance.

## Features

- **High-Speed Scanning:** Employs multi-threading to check thousands of paths per minute.
- **Intelligent Status Code Analysis:** Reports any response that is not a `404 Not Found`, helping to identify interesting endpoints like redirects, forbidden pages, and server errors.
- **Efficient Reconnaissance:** Uses `HEAD` requests to quickly check for a resource's existence without downloading its content.
- **Customizable:** Allows users to specify the target URL, wordlist, and thread count.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Hankari-rat/dirbuster.git
    cd dirbuster
    ```

2.  **(Recommended) Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source v-env/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Get a wordlist:** A good starting point is the `common.txt` file from the [SecLists](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/common.txt) repository. Download it and place it in the project folder.

## Usage

The basic syntax is:
```bash
python dirbuster.py -u <target_url> -w <wordlist_file> [options]
```
  

### Examples

**1. Scan a target using a wordlist named wordlist.txt and 50 threads:**
```bash
python dirbuster.py -u http://example.com -w wordlist.txt -t 50
```
  

**2. Perform a more aggressive scan with 100 threads:**
```bash
python dirbuster.py -u http://scanme.nmap.org -w wordlist.txt -t 100
```
  

## Disclaimer

This tool is for educational and authorized testing purposes only. Do not use it on systems you do not have permission to test. The user is responsible for all their actions.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.