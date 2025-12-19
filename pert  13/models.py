# models.py
from dataclasses import dataclass

@dataclass
class Product:
    """Model data untuk Produk."""
    id: str
    name: str
    price: float

@dataclass
class CartItem:
    """Model data untuk item di dalam keranjang belanja."""
    product: Product
    quantity: int

    @property
    def subtotal(self) -> float:
        """Menghitung subtotal otomatis."""
        return self.product.price * self.quantity
    
    