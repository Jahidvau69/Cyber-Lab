import os
import time
import socket
import shutil
import platform
import subprocess
from command_center import command_center

G = "\033[1;92m"
C = "\033[1;96m"
W = "\033[1;97m"
Y = "\033[1;93m"
R = "\033[1;91m"
RESET = "\033[0m"

def clear():
    os.system("clear")

def line():
    print(G + "━" * 42 + RESET)

def ram():
    try:
        d = {}
        with open("/proc/meminfo") as f:
            for x in f:
                k, v = x.split(":")
                d[k] = int(v.strip().split()[0])
        total = d["MemTotal"]
        used = total - d.get("MemAvailable", d["MemFree"])
        return used // 1024, total // 1024
    except:
        return 0, 0

def cpu():
    try:
        with open("/proc/stat") as f:
            a = list(map(int, f.readline().split()[1:]))
        time.sleep(.1)
        with open("/proc/stat") as f:
            b = list(map(int, f.readline().split()[1:]))
        total = sum(b)-sum(a)
        idle = (b[3]+b[4])-(a[3]+a[4])
        return round((1-idle/total)*100, 1) if total else 0
    except:
        return 0

def ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8",80))
        result = s.getsockname()[0]
        s.close()
        return result
    except:
        return "Offline"

def dashboard():
    clear()
    used,total = ram()

    line()
    print(G + r"""
   ██████╗██╗   ██╗██████╗ ███████╗██████╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗
  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║
   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝

   ██╗      █████╗ ██████╗
   ██║     ██╔══██╗██╔══██╗
   ██║     ███████║██████╔╝
   ██║     ██╔══██║██╔══██╗
   ███████╗██║  ██║██████╔╝
   ╚══════╝╚═╝  ╚═╝╚═════╝
""" + RESET)
    print(C + "             C Y B E R L A B  PRO" + RESET)
    print("\033[1;92m" + "     𝗗𝗘𝗩: 𝗝𝟰𝗛𝟭𝗗 𝗩𝟰𝗨" + RESET)
    print("\033[1;92m" + "     𝗙𝗕: 𝗔𝗹𝗳𝗮 𝗝𝗮𝗵𝗶𝗱" + RESET)
    line()

    print(C + "\n  [ SYSTEM INTELLIGENCE ]" + RESET)
    print(W + f"  OS           : {platform.system()}")
    print(f"  Architecture : {platform.machine()}")
    print(f"  Python       : {platform.python_version()}" + RESET)

    print(C + "\n  [ RESOURCE MONITOR ]" + RESET)
    print(G + f"  RAM : {used}/{total} MB")
    print(f"  CPU : {cpu()}%" + RESET)

    print(C + "\n  [ NETWORK STATUS ]" + RESET)
    print(G + "  Local IP : " + W + ip())
    print(G + "  Status   : ONLINE" + RESET)

    line()
    print(C + "  [ CYBER OPERATIONS ]" + RESET)
    print(G + """
  [01] DNS / IP LOOKUP
  [02] WHOIS LOOKUP
  [03] PORT CHECKER
  [04] NMAP SCANNER
  [05] TRAFFIC DETECTOR
  [06] LOCAL FLASK SERVER
  [07] REFRESH DASHBOARD
  [08] COMMAND CENTER
  [00] EXIT
""" + RESET)
    line()

def pause():
    input(Y + "\n  PRESS ENTER TO CONTINUE..." + RESET)

def main():
    while True:
        dashboard()
        c = input(G + "\n  CYBERLAB@PRO >> " + RESET).strip()

        if c == "1":
            host = input("Domain: ").strip()
            try:
                print(socket.gethostbyname_ex(host))
            except Exception as e:
                print(e)
            pause()

        elif c == "2":
            host = input("Domain: ").strip()
            if shutil.which("whois"):
                subprocess.run(["whois",host])
            else:
                print("Install: pkg install whois")
            pause()

        elif c == "3":
            host = input("Host: ").strip()
            try:
                port = int(input("Port: "))
                s = socket.socket()
                s.settimeout(3)
                result = s.connect_ex((host,port))
                s.close()
                print(G + "[OPEN]" if result == 0 else R + "[CLOSED]", port)
            except Exception as e:
                print(e)
            pause()

        elif c == "4":
            if shutil.which("nmap"):
                host = input("Authorized host: ").strip()
                subprocess.run(["nmap","-sT","-F",host])
            else:
                print("Install: pkg install nmap")
            pause()

        elif c == "5":
            subprocess.run(["python","detector.py"])
            pause()

        elif c == "6":
            subprocess.run(["python","server.py"])
            pause()

        elif c == "7":
            continue

        elif c == "8":
            command_center()

        elif c == "0":
            print(G + "STAY SECURE. CYBERLAB OFFLINE." + RESET)
            break

        else:
            print(R + "INVALID OPTION!" + RESET)
            time.sleep(1)

if __name__ == "__main__":
    main()
