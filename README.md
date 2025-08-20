🛡️ Penetration Testing Toolkit – Documentation

This toolkit is a Python-based project that provides security testing modules for ethical penetration testing and learning purposes. It includes multiple modules, each targeting a different aspect of security analysis.

⚠️ Disclaimer: This toolkit is strictly for educational and authorized security testing only. Unauthorized use against systems without explicit permission is illegal.


## 📂 Modules  

### 🔹 1. Port Scanner  
Scans a target host for **open TCP ports**.  
- Multi-threaded scanning for faster results  
- Supports port ranges  
- Identifies open ports  

**Example:**  
```bash
Enter host to scan: scanme.nmap.org  
Enter start port: 20  
Enter end port: 100  
[+] Port 22 is OPEN  
[+] Port 80 is OPEN

2. Brute Forcer (HTTP Logins)

Performs a brute force attack on web login forms.

Requires a username and a password wordlist

Tests login attempts until successful

Uses HTTP POST requests
2. Brute Forcer (HTTP Logins)



3. Directory Fuzzer

Finds hidden directories and files on websites.

Uses a wordlist of common directories

Detects status codes (200, 403)

Helps discover admin panels, backups, etc.

Example:

Enter target URL: http://testphp.vulnweb.com/  
Enter wordlist file: common.txt  
[+] Found directory: /admin  
[+] Found directory: /uploads  


4. Banner Grabber

Fetches service banners (software info) from a target.

Works with FTP, HTTP, SSH, SMTP, etc.

Identifies service versions for further research

Example:

Enter target IP: 192.168.1.10  
Enter target port: 21  
[+] Banner: 220 (vsFTPd 3.0.3)


🖥️ Installation & Usage

Clone the repository:

git clone https://github.com/yourusername/penetration-testing-toolkit.git
cd penetration-testing-toolkit


Install dependencies:

pip install -r requirements.txt


Run the toolkit:

python main.py

🚀 Future Improvements

SQL Injection Tester

XSS Scanner

Password Hash Cracker

Result logging to files