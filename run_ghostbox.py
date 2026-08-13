from proxy import Proxy
from proxy.http.proxy import HttpProxyBasePlugin
from proxy.http.parser import HttpParser
import time

BAD = [b"invite=123", b"gold=lottery", b"<script>", b"lottery"]

class GhostBoxDefenderPlugin(HttpProxyBasePlugin):
    def handle_client_request(self, request: HttpParser) -> HttpParser:
        url = (request.path or b"").lower()
        for b in BAD:
            if b in url:
                print(f"\n🚨 BLOCKED {b.decode()} -> {request.path[:100]}\n\a")
                with open("BLOCKED.txt","a") as f:
                    f.write(f"{time.ctime()} BLOCKED {b.decode()} {request.path[:200]}\n")
        return request

print("🔥 GHOSTBOX LIVE ON :8080")
with Proxy(["--port","8080","--hostname","127.0.0.1","--plugins",__name__+".GhostBoxDefenderPlugin"]):
    pass
