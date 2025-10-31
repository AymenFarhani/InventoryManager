from repositories.inventory_repository import InventoryRepository
from services.inventory_service import InventoryService
from utils.exceptions import InvalidProductData, ProductNotFound

from entities.book import Book
from entities.laptop import Laptop
from entities.phone import Phone

def prompt_float(prompt: str) -> float:
    while True:
        val = input(prompt).strip()
        try:
            return float(val)
        except ValueError:
            print("Please enter a valid number.")

def add_product_flow(service: InventoryService):
    print("Choose type: [1] Book, [2] Laptop, [3] Phone")
    kind = input("Type (1/2/3): ").strip()
    if kind not in ("1","2","3"):
        print("Invalid type.")
        return
    name = input("Name: ").strip()
    price = prompt_float("Price: ")
    try:
        if kind == "1":
            author = input("Author: ").strip()
            pages = int(input("Pages: ").strip() or 0)
            product = Book(id=None, name=name, price=price, author=author, pages=pages)
        elif kind == "2":
            brand = input("Brand: ").strip()
            ram = int(input("RAM (GB): ").strip() or 0)
            product = Laptop(id=None, name=name, price=price, brand=brand, ram_gb=ram)
        else:
            model = input("Model: ").strip()
            os = input("OS: ").strip()
            product = Phone(id=None, name=name, price=price, model=model, os=os)

        service.add_product(product)
        print(f"✅ Product added with id {product.id}")
    except InvalidProductData as e:
        print(f"Invalid product data: {e}")
    except Exception as e:
        print("Error adding product:", e)

def list_products_flow(service: InventoryService):
    products = service.list_products()
    if not products:
        print("Inventory is empty.")
        return
    for p in products:
        base = f"ID: {p.id} | Type: {p.__class__.__name__} | Name: {p.name} | Price: {p.price}"
        # include type-specific details
        if isinstance(p, Book):
            extras = f"| Author: {p.author} | Pages: {p.pages}"
        elif isinstance(p, Laptop):
            extras = f"| Brand: {p.brand} | RAM: {p.ram_gb}GB"
        elif isinstance(p, Phone):
            extras = f"| Model: {p.model} | OS: {p.os}"
        else:
            extras = ""
        print(base, extras)

def delete_product_flow(service: InventoryService):
    try:
        pid = int(input("Product id to delete: ").strip())
        service.delete_product(pid)
        print("✅ Product deleted.")
    except ValueError:
        print("Invalid id.")
    except ProductNotFound as e:
        print(e)

def update_product_flow(service: InventoryService):
    try:
        pid = int(input("Product id to update: ").strip())
    except ValueError:
        print("Invalid id.")
        return
    try:
        p = service.get_product(pid)
        print("Leave blank to keep current value.")
        new_name = input(f"Name [{p.name}]: ").strip()
        new_price = input(f"Price [{p.price}]: ").strip()
        updates = {}
        if new_name:
            updates["name"] = new_name
        if new_price:
            try:
                updates["price"] = float(new_price)
            except ValueError:
                print("Invalid price. Skipping price update.")
        # allow some type-specific updates
        if hasattr(p, "author"):
            new_author = input(f"Author [{getattr(p,'author')}]: ").strip()
            if new_author:
                updates["author"] = new_author
            new_pages = input(f"Pages [{getattr(p,'pages')}]: ").strip()
            if new_pages:
                try:
                    updates["pages"] = int(new_pages)
                except ValueError:
                    print("Invalid pages, skipping.")
        if hasattr(p, "brand"):
            new_brand = input(f"Brand [{getattr(p,'brand')}]: ").strip()
            if new_brand:
                updates["brand"] = new_brand
            new_ram = input(f"RAM (GB) [{getattr(p,'ram_gb')}]: ").strip()
            if new_ram:
                try:
                    updates["ram_gb"] = int(new_ram)
                except ValueError:
                    print("Invalid RAM, skipping.")
        if hasattr(p, "model"):
            new_model = input(f"Model [{getattr(p,'model')}]: ").strip()
            if new_model:
                updates["model"] = new_model
            new_os = input(f"OS [{getattr(p,'os')}]: ").strip()
            if new_os:
                updates["os"] = new_os

        updated = service.update_product(pid, updates)
        print("✅ Updated:", updated)
    except ProductNotFound as e:
        print(e)
    except Exception as e:
        print("Error updating product:", e)

def main():
    repo = InventoryRepository()
    service = InventoryService(repo)
    print("=== Inventory Manager ===")
    while True:
        print("\n(A)dd product, (L)ist, (U)pdate, (D)elete, (Q)uit")
        choice = input("Choice: ").strip().lower()
        if choice == "a":
            add_product_flow(service)
        elif choice == "l":
            list_products_flow(service)
        elif choice == "d":
            delete_product_flow(service)
        elif choice == "u":
            update_product_flow(service)
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown option.")

if __name__ == "__main__":
    main()
