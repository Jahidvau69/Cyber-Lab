import socket
import time

host = "example.com"
port = 443

print("=== CHEF NETWORK MONITOR ===")

while True:
    try:
        start = time.time()

        s = socket.create_connection(
            (host, port), timeout=5
        )

        delay = (time.time() - start) * 1000
        s.close()

        print(f"[ONLINE] {host} | {delay:.2f} ms")

    except OSError as e:
        print(f"[ERROR] {e}")

    time.sleep(5)
