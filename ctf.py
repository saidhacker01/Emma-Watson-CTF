import re
import base64
import requests
import hashlib
import os
import zipfile
from bs4 import BeautifulSoup
from colorama import Fore, Style, init

init(autoreset=True)

# ========================
# FLAG FINDER
# ========================
def find_flags(text):
    if not text:
        return []
    return re.findall(r'flag\{.*?\}', text, re.IGNORECASE)

def print_flags(results):
    found = False
    for r in results:
        flags = find_flags(r)
        if flags:
            print(Fore.GREEN + f"[+] FLAG FOUND: {flags}")
            found = True
    if not found:
        print(Fore.RED + "[-] Flag topilmadi")

# ========================
# CRYPTO
# ========================
def base64_decode(data):
    try:
        return base64.b64decode(data).decode()
    except:
        return ""

def caesar_brute(text):
    results = []
    for shift in range(26):
        decoded = ""
        for c in text:
            if c.isalpha():
                base = ord('a') if c.islower() else ord('A')
                decoded += chr((ord(c) - base - shift) % 26 + base)
            else:
                decoded += c
        results.append(decoded)
    return results

def xor_brute(text):
    results = []
    for key in range(1, 256):
        try:
            decoded = ''.join(chr(ord(c) ^ key) for c in text)
            results.append(decoded)
        except:
            pass
    return results

def crypto_module():
    data = input("Matn kiriting: ")
    print(Fore.CYAN + "[*] Crypto analiz...")

    results = [data]

    b64 = base64_decode(data)
    if b64:
        results.append(b64)

    results.extend(caesar_brute(data))
    results.extend(xor_brute(data))

    print_flags(results)

# ========================
# HASH CRACK
# ========================
def hash_crack():
    hash_value = input("Hash kiriting: ").strip()
    wordlist = input("Wordlist fayl yo‘li: ").strip()

    if not os.path.exists(wordlist):
        print("Wordlist topilmadi")
        return

    print(Fore.CYAN + "[*] Hash crack boshlanmoqda...")

    try:
        with open(wordlist, 'r', errors="ignore") as f:
            for word in f:
                word = word.strip()

                if hashlib.md5(word.encode()).hexdigest() == hash_value:
                    print(Fore.GREEN + f"[+] MD5: {word}")
                    return

                if hashlib.sha1(word.encode()).hexdigest() == hash_value:
                    print(Fore.GREEN + f"[+] SHA1: {word}")
                    return

        print(Fore.RED + "[-] Topilmadi")

    except Exception as e:
        print("Xatolik:", e)

# ========================
# WEB SCAN
# ========================
def web_scan():
    url = input("URL kiriting: ").strip()

    print(Fore.CYAN + "[*] Web scanning...")

    try:
        r = requests.get(url, timeout=10)
        html = r.text

        soup = BeautifulSoup(html, "html.parser")
        results = [html]

        for s in soup.find_all("script"):
            if s.string:
                results.append(s.string)

        print_flags(results)

    except Exception as e:
        print("Xatolik:", e)

# ========================
# DIRECTORY BRUTE
# ========================
def dir_brute():
    url = input("URL (https://site.com): ").strip()
    wordlist = input("Wordlist: ").strip()

    if not os.path.exists(wordlist):
        print("Wordlist topilmadi")
        return

    print(Fore.CYAN + "[*] Dir brute boshlanmoqda...")

    try:
        with open(wordlist, 'r', errors="ignore") as f:
            for word in f:
                word = word.strip()
                full_url = f"{url}/{word}"

                try:
                    r = requests.get(full_url, timeout=5)
                    if r.status_code == 200:
                        print(Fore.GREEN + f"[+] Found: {full_url}")
                except:
                    pass

    except Exception as e:
        print("Xatolik:", e)

# ========================
# FILE SCAN
# ========================
def file_scan():
    path = input("Fayl yo‘li: ").strip()

    if not os.path.exists(path):
        print("Fayl topilmadi")
        return

    print(Fore.CYAN + "[*] File scanning...")

    try:
        with open(path, "rb") as f:
            content = f.read().decode(errors="ignore")

        print_flags([content])

    except Exception as e:
        print("Xatolik:", e)

# ========================
# STEGO
# ========================
def stego():
    path = input("Rasm yo‘li: ").strip()

    if not os.path.exists(path):
        print("Fayl topilmadi")
        return

    print(Fore.CYAN + "[*] Stego tekshiruv...")

    os.system(f"steghide extract -sf {path}")
    os.system(f"binwalk {path}")
    os.system(f"exiftool {path}")

# ========================
# ZIP CRACK
# ========================
def zip_crack():
    zip_path = input("ZIP fayl: ").strip()
    wordlist = input("Wordlist: ").strip()

    if not os.path.exists(zip_path) or not os.path.exists(wordlist):
        print("Fayl topilmadi")
        return

    print(Fore.CYAN + "[*] ZIP cracking...")

    try:
        z = zipfile.ZipFile(zip_path)

        with open(wordlist, 'r', errors="ignore") as f:
            for word in f:
                word = word.strip()
                try:
                    z.extractall(pwd=word.encode())
                    print(Fore.GREEN + f"[+] Parol topildi: {word}")
                    return
                except:
                    pass

        print(Fore.RED + "[-] Parol topilmadi")

    except Exception as e:
        print("Xatolik:", e)

# ========================
# MAIN MENU
# ========================
def main():
    while True:
        print(Fore.YELLOW + """
========= CTF MASTER PRO =========

1. Crypto Attack
2. Hash Crack
3. Web Scan
4. Directory Brute
5. File Scan (Forensics)
6. Steganography
7. ZIP Crack
0. Exit

=================================
""")

        choice = input("Tanlang: ").strip()

        if choice == "1":
            crypto_module()
        elif choice == "2":
            hash_crack()
        elif choice == "3":
            web_scan()
        elif choice == "4":
            dir_brute()
        elif choice == "5":
            file_scan()
        elif choice == "6":
            stego()
        elif choice == "7":
            zip_crack()
        elif choice == "0":
            print("Chiqildi")
            break
        else:
            print("Noto‘g‘ri tanlov")

if __name__ == "__main__":
    main()
