import unittest
from app import app

class TestProductService(unittest.TestCase):
    def test_products(self):
        client = app.test_client()
        res = client.get("/products")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.get_json()), 3)

if __name__ == "__main__":
    unittest.main()
