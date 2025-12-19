# main_app.py
import logging
import sys

# Import dari file lain (Modularity)
from models import Product
from repositories import ProductRepository
from services import IPaymentProcessor, ShoppingCart, CashPayment, DebitCardPayment

# Setup Logging Utama
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s [%(name)s]: %(message)s',
    datefmt='%H:%M:%S'
)
LOGGER = logging.getLogger('APP')

class PosApp:
    """
    Kelas Orchestrator. 
    Tugasnya menghubungkan Repository, Service, dan User Interface (CLI).
    Menerapkan Dependency Injection.
    """
    def __init__(self, repository: ProductRepository, payment_processor: IPaymentProcessor):
        # Dependency Injection: App tidak membuat objek sendiri, tapi menerima dari luar
        self.repository = repository
        self.payment_processor = payment_processor
        self.cart = ShoppingCart()
        LOGGER.info("POS Application Initialized.")

    def _display_menu(self):
        LOGGER.info("\n--- DAFTAR PRODUK ---")
        for p in self.repository.get_all():
            print(f"[{p.id}] {p.name} - Rp {p.price:,.0f}")

    def _handle_add_item(self):
        product_id = input("Masukkan ID Produk: ").strip().upper()
        product = self.repository.get_by_id(product_id)
        
        if not product:
            LOGGER.warning("Produk tidak ditemukan.")
            return

        try:
            qty_input = input("Jumlah (default 1): ")
            quantity = int(qty_input) if qty_input else 1
            if quantity <= 0: raise ValueError
            
            self.cart.add_item(product, quantity)
        except ValueError:
            LOGGER.error("Jumlah tidak valid.")

    def _handle_checkout(self):
        total = self.cart.total_price
        if total == 0:
            LOGGER.warning("Keranjang kosong.")
            return

        print(f"\nTotal Belanja: Rp {total:,.0f}")
        
        # Delegasi ke Payment Processor (Polymorphism)
        success = self.payment_processor.process(total)
        
        if success:
            LOGGER.info("TRANSAKSI BERHASIL.")
            self._print_receipt()
            self.cart = ShoppingCart() # Reset cart
        else:
            LOGGER.error("TRANSAKSI GAGAL.")

    def _print_receipt(self):
        print("\n--- STRUK PEMBELIAN ---")
        for item in self.cart.get_items():
            print(f"{item.product.name} x{item.quantity} = Rp {item.subtotal:,.0f}")
        print(f"TOTAL AKHIR: Rp {self.cart.total_price:,.0f}")
        print("-----------------------")

    def run(self):
        while True:
            print("\n=== MENU POS ===")
            print("1. Tampilkan Produk")
            print("2. Tambah ke Keranjang")
            print("3. Checkout")
            print("4. Keluar")
            
            choice = input("Pilih opsi (1-4): ")
            
            if choice == "1":
                self._display_menu()
            elif choice == "2":
                self._handle_add_item()
            elif choice == "3":
                self._handle_checkout()
            elif choice == "4":
                LOGGER.info("Aplikasi dihentikan.")
                break
            else:
                LOGGER.warning("Pilihan tidak valid.")

# --- TITIK MASUK UTAMA ---
if __name__ == "__main__":
    # 1. Siapkan Sparepart (Repository)
    repo = ProductRepository()
    
    # 2. Siapkan Metode Pembayaran (Challenge: Ganti CashPayment ke DebitCardPayment)
    #payment_method = CashPayment() #     
    payment_method = DebitCardPayment()   # <-- Kode Baru (Debit)
    # 3. Rakit Aplikasi (Inject Dependencies)
    app = PosApp(repository=repo, payment_processor=payment_method)
    
    # 4. Jalankan
    app.run()
