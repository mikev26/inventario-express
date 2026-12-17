import json
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from src.app import create_server

class InventoryApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def get_json(self, path):
        with urlopen(self.base_url + path, timeout=3) as response:
            return response.status, json.loads(response.read().decode("utf-8"))

    def test_health_endpoint(self):
        status, body = self.get_json("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok", "message": "Sistema de inventario activo"})

    def test_products_endpoint(self):
        status, body = self.get_json("/products")
        self.assertEqual(status, 200)
        self.assertEqual(body[0], {"id": 1, "name": "Arroz", "stock": 25})
        self.assertEqual(len(body), 2)

    def test_unknown_route_returns_404(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base_url + "/no-existe", timeout=3)
        self.assertEqual(error.exception.code, 404)

if __name__ == "__main__":
    unittest.main(verbosity=2)
