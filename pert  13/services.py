# services.py
import logging
from abc import ABC, abstractmethod
from models import Product, CartItem

LOGGER = logging.getLogger('SERVICES')

# --- 1. ABSTRAKSI PEMBAYARAN (Interface) ---
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass

# --- 2. IMPLEMENTASI PEMBAYARAN (Concrete) ---
class CashPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Memproses pembayaran TUNAI sejumlah: Rp {amount:,.0f}")
        return True

# Menambahkan fitur pembayaran baru tanpa mengubah interface
class DebitCardPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Menggesek KARTU DEBIT sejumlah: Rp {amount:,.0f}")
        LOGGER.info("Menghubungkan ke Bank Gateway... Transaksi Disetujui.")
        return True

# --- 3. LOGIKA KERANJANG BELANJA ---
class ShoppingCart:
    """Mengelola item belanjaan (SRP)."""
    
    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = CartItem(product=product, quantity=quantity)
        
        LOGGER.info(f"Added {quantity}x {product.name} to cart.")

    def get_items(self) -> list[CartItem]:
        return list(self._items.values())

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self._items.values())
    

