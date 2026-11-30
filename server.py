#!/usr/bin/env bash
import json
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from currency import fetch_rates

PORT = 5000
HOSTNAME = socket.gethostname()


class Control(BaseHTTPRequestHandler):

    def reply(self, status, data):
        data["server:"] = HOSTNAME 
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        params = parse_qs(url.query)

        if url.path == "/health":
            self.reply(200, {"status": "ok"})

        elif url.path == "/convert":
            base = params.get("from", [""])[0]
            target = params.get("to", [""])[0].upper()
            amount_text = params.get("amount", [""])[0]

            try:
                amount = float(amount_text)
            except ValueError:
                self.reply(400, {"error": "amount must be a number"})
                return

            rates = fetch_rates(base)
            if rates is None:
                self.reply(502, {"error": "could not fetch rates"})
                return

            if target not in rates:
                self.reply(400, {"error": "unknown currency"})
                return

            result = round(amount * rates[target], 2)
            self.reply(200, {"result": result})

        elif url.path == "/rates":
            base = params.get("base", ["USD"])[0]
            search = params.get("search", [""])[0].upper()

            rates = fetch_rates(base)
            if rates is None:
                self.reply(502, {"error": "could not fetch rates"})
                return

            found = {}
            for code in rates:
                if search in code:
                    found[code] = rates[code]

            self.reply(200, {"count": len(found), "rates": found})

        else:
            self.reply(404, {"error": "not found"})


if __name__ == "__main__":
    print("Serving on port {} (host: {})".format(PORT, HOSTNAME))
    server = HTTPServer(("0.0.0.0", PORT), Control)
    server.serve_forever()
