#!/usr/bin/env python3
"""Serve FerOS HTTPS certificates over local HTTP for installation on a Lumia.

Usage (from repo root):
    python tools/serve_certs.py

Then open http://<PC-IP>:8088/ in Internet Explorer on the phone.
"""

import http.server
import os
import socket
import socketserver

PORT = 8088
CERT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certs")


class CertHandler(http.server.SimpleHTTPRequestHandler):
    def guess_type(self, path):
        if path.lower().endswith(".cer"):
            return "application/x-x509-ca-cert"
        return super().guess_type(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.address_string(), fmt % args), flush=True)


class ReusableServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def local_ips():
    ips = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            addr = info[4][0]
            if not addr.startswith("127."):
                ips.add(addr)
    except OSError:
        pass
    return sorted(ips)


def main():
    os.chdir(CERT_DIR)
    with ReusableServer(("0.0.0.0", PORT), CertHandler) as httpd:
        print("FerOS certificate server")
        print("Serving: %s" % CERT_DIR)
        print("Open this URL in Internet Explorer on the phone:")
        ips = local_ips()
        if ips:
            for ip in ips:
                print("  http://%s:%d/" % (ip, PORT))
        else:
            print("  http://<PC-IP>:%d/" % PORT)
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
