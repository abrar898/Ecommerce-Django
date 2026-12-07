"""Seed the store with a demo catalogue so a fresh deploy is never empty.

Usage:  python manage.py seed_demo          (no-op if products already exist)
        python manage.py seed_demo --reset  (wipe catalogue and reseed)
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from products.models import Category, ColorVariant, Product, ProductImage, SizeVariant

IMAGE_DIR = Path(settings.BASE_DIR) / "html" / "images" / "img" / "product"

CATEGORIES = ["Clothing", "Shoes", "Bags", "Accessories"]

# (name, category, price, image number, description)
PRODUCTS = [
    ("Retro Runner Sneaker", "Shoes", 89, 1,
     "A heritage running silhouette with suede overlays, a cushioned midsole and a grippy gum outsole."),
    ("Utility Overshirt", "Clothing", 69, 2,
     "Camel cotton-twill overshirt with flap chest pockets. Wear it buttoned or open over a tee."),
    ("Classic Leather Sneaker", "Shoes", 79, 3,
     "Minimal low-top in smooth navy leather on a clean white cupsole. Goes with everything."),
    ("Suede Shirt Jacket", "Clothing", 119, 4,
     "Soft faux-suede shirt jacket with a relaxed fit and a single patch pocket."),
    ("Abstract Graphic Tee", "Clothing", 29, 5,
     "Heavyweight cotton tee with an abstract line print across the chest."),
    ("Wool Blend Scarf", "Accessories", 35, 6,
     "Warm herringbone wool-blend scarf with fringed edges."),
    ("Leather Day Backpack", "Bags", 129, 7,
     "Compact backpack in brown leather with a zipped front pocket and padded straps."),
    ("Pique Polo Shirt", "Clothing", 45, 8,
     "Navy cotton pique polo with contrast tipping on the collar and cuffs."),
    ("Floral Print Tee", "Clothing", 32, 9,
     "Black oversized tee with a bold botanical print on the shoulder."),
    ("Eau de Toilette Duo", "Accessories", 59, 10,
     "Two fresh, woody fragrances in a gift-ready box. 2 x 80 ml."),
    ("Travel Tech Backpack", "Bags", 99, 11,
     "Structured white backpack with a padded laptop sleeve and a clamshell opening."),
    ("Camo Windbreaker", "Clothing", 85, 12,
     "Lightweight hooded windbreaker in a soft camo print with a drawcord hem."),
    ("Leather Briefcase", "Bags", 159, 13,
     "Slim brown leather briefcase with top handles and a detachable shoulder strap."),
    ("Gold Cufflinks", "Accessories", 49, 14,
     "Polished gold-tone rectangular cufflinks, presented in a gift box."),
]

SIZES = [("S", 0), ("M", 0), ("L", 5), ("XL", 10)]
COLORS = [("Black", 0), ("Navy", 0), ("Sand", 0)]


class Command(BaseCommand):
    help = "Populate the catalogue with demo products"

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Delete existing products first")

    def handle(self, *args, **opts):
        if opts["reset"]:
            Product.objects.all().delete()
            Category.objects.all().delete()
        elif Product.objects.exists():
            self.stdout.write("Catalogue already has products; skipping (use --reset to reseed).")
            return

        cats = {name: Category.objects.get_or_create(category_name=name)[0] for name in CATEGORIES}
        sizes = [SizeVariant.objects.get_or_create(size_name=n, defaults={"price": p})[0] for n, p in SIZES]
        colors = [ColorVariant.objects.get_or_create(color_name=n, defaults={"price": p})[0] for n, p in COLORS]

        for name, cat, price, img, desc in PRODUCTS:
            product = Product.objects.create(
                product_name=name, category=cats[cat], price=price, product_description=desc
            )
            if cat == "Clothing":
                product.size_variant.set(sizes)
                product.color_variant.set(colors)
            path = IMAGE_DIR / f"product-{img}.jpg"
            if path.exists():
                with path.open("rb") as fh:
                    pi = ProductImage(product=product)
                    pi.image.save(path.name, File(fh), save=True)

        # Use a representative product photo for each category tile.
        for cat in cats.values():
            first = ProductImage.objects.filter(product__category=cat).first()
            if first and not cat.category_image:
                cat.category_image = first.image.name
                cat.save()

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(PRODUCTS)} products in {len(CATEGORIES)} categories."))
