import pytest
from netguard.core import NetGuardScanner

def test_scanner():
    scanner = NetGuardScanner("127.0.0.1")
    ports = scanner.scan_common_ports()
    assert isinstance(ports, list)
