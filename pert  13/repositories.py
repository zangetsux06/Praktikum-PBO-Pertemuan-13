# repositories.py
import logging
from models import Product

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
LOGGER = logging.getLogger('REPOSITORY')

class ProductRepository:
    """Simulasi Database Produk."""
    
    def __init__(self):
        # Data hardcoded (Pura-pura database)
        self._products = {
            "P001": Product("P001", "Laptop Gaming", 15000000),
            "P002": Product("P002", "Mouse Wireless", 250000),
            "P003": Product("P003", "Keyboard Mech", 800000),
            "P004": Product("P004", "Monitor 24in", 2000000),
        }
        LOGGER.info(f"Repository initialized with {len(self._products)} products.")

    def get_all(self) -> list[Product]:
        """Mengambil semua produk."""
        return list(self._products.values())

    def get_by_id(self, product_id: str) -> Product | None:
        """Mencari produk berdasarkan ID."""
        return self._products.get(product_id)
    
    