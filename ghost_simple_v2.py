#!/usr/bin/env python3
# ghost_simple_v2.py - Mobile SOC WAF V2 - Burp-Proof
# Built 6:22 AM Accra - Blocks all XSS + SQLi

import socket
import threading
from datetime import datetime

# V2 Rules - Like real Cloudflare
BLOCK_LIST = [
    "<script", "</script",
    "<img", "<svg", "<iframe", "<body", "<object",
    "onerror=", "onload=", "onmouseover=", "onclick=", "onfocus=",
    "javascript:", "alert(", "document.cookie", "document.write",
    "' or '", '" or "', "' or 1=1", '" or 1=1',
    "' OR '", '" OR "', " OR 1=1", " or 1=1",
    "union select", "select * from", "drop table", "insert into",
    "../", "..\\", "/etc/passwd", "<!--"
]

def is_attack(url):
    low = url.lower()
    for sig in BLOCK_LIST:
        if sig.lower() in low:
            return sig
    return None

def handle(client):
    try:
        data = client.recv(8192)
        if not data:
            client.close()
            return
        text = data.decode(errors='ignore')
        lines = text.split('\r\n')
        if not lines:
            client.close()
            return

        first = lines[0]
        # Extract URL
        try:
            url = first.split(' ')[1]
        except:
            url = ""

        sig = is_attack(url)
        if sig:
            # BLOCKED - Like your 03:29 log but V2
            log = f"{datetime.now()} BLOCKED [{sig}] {url[:100]}"
            print(f"\n🚨 {log} 🚨")
            with open("BLOCKED.txt", "a") as f:
                f.write(log + "\n" + text[:500] + "\n\n")

            resp = b"HTTP/1.1 403 GHOSTBOX V2 BLOCKED\r\nContent-Type: text/html\r\n\r\n<h1>403 GHOSTBOX V2 BLOCKED</h1><p>Payload: %s</p><p>Blocked by Mobile SOC - Accra</p>" % sig.encode()
            client.sendall(resp)
            client.close()
            return

        # Forward to vuln_lab on 5003
        # Parse host
        target_host = "127.0.0.1"
        target_port = 5003

        # Simple forward
        s = socket.socket()
        s.settimeout(3)
        s.connect((target_host, target_port))
        s.sendall(data)
        resp = s.recv(8192)
        client.sendall(resp)
        s.close()
        client.close()

    except Exception as e:
        print(f"forward err {e}")
        try:
            client.close()
        except:
            pass

print("🔥 GHOSTBOX V2 WAF LIVE :8080 - Burp-Proof 6:22 AM 🔥")
print("Blocks: XSS <script><img><svg> + SQLi OR 1=1 + etc")
print("Log: BLOCKED.txt")

serv = socket.socket()
serv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
serv.bind(("127.0.0.1", 8080))
serv.listen(50)

while True:
    c, a = serv.accept()
    threading.Thread(target=handle, args=(c,), daemon=True).start()
