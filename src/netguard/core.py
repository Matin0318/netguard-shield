import socket
from concurrent.futures import ThreadPoolExecutor

class NetGuardScanner:
    def __init__(self, target_host="127.0.0.1"):
        self.target_host = target_host

    def scan_port(self, port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                result = s.connect_ex((self.target_host, port))
                if result == 0:
                    return port, "OPEN"
        except Exception:
            pass
        return port, "CLOSED"

    def scan_common_ports(self):
        common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]
        open_ports = []
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = {executor.submit(self.scan_port, p): p for p in common_ports}
            for future in futures:
                port, status = future.result()
                if status == "OPEN":
                    open_ports.append(port)
        return open_ports
