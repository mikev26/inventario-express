import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PRODUCTS = [
    {"id": 1, "name": "Arroz", "stock": 25},
    {"id": 2, "name": "Aceite", "stock": 10},
]

class InventoryHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            data = {"status": "ok", "message": "Sistema de inventario activo"}
            self._send_json(200, data)
        elif self.path == "/products":
            self._send_json(200, PRODUCTS)
        elif self.path == "/":
            self._send_json(200, {"application": "Inventario Express", "message": "API de inventario disponible"})
        else:
            self._send_json(404, {"status": "error", "message": "Recurso no encontrado"})

    def _send_json(self, status, data):
        payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        pass

def create_server(host="127.0.0.1", port=5000):
    return HTTPServer((host, port), InventoryHandler)

if __name__ == "__main__":
    server = create_server(host="0.0.0.0", port=5000)
    print("Inventario Express activo en http://0.0.0.0:5000")
    server.serve_forever()
