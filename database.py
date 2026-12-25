"""Everything needed to set up and connect to the SQLite database."""

import sqlite3

from menu_data import SAMPLE_PRODUCTS

# Name of the database file (created automatically)
DATABASE = "spicy.db"


def get_connection():
    """Open a connection to the database."""
    connection = sqlite3.connect(DATABASE)

    # Lets us read columns by name, for example user["email"]
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the tables and add the sample menu if it is empty."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT,
                description TEXT,
                price REAL,
                category TEXT,
                image TEXT
            )
        """)

        # Count the dishes so they are only added once
        count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]

        if count == 0:
            connection.executemany(
                """
                INSERT INTO products (name, description, price, category, image)
                VALUES (?, ?, ?, ?, ?)
                """,
                SAMPLE_PRODUCTS,
            )
        else:
            # Keep local images in existing databases.
            local_images = (
                (
                    "traditional-south-indian-meal-rice-sambar-rasam-avial-on-banana-leaf-free-photo.webp",
                    "Madurai Veg Meals",
                ),
                (
                    "Screenshot_2026-10-27_220817_1793119114952_qdl8_1793119134429_lruv_d81d649e-c533-47e2-9efb-82253af63fea_cHyq.webp",
                    "Paneer Pepper Fry",
                ),
                (
                    "WhatsApp-Image-2026-12-24-at-5.32.27-AM-Mutton-Chukka.jpeg",
                    "Mutton Chukka",
                ),
                (
                    "WhatsApp-Image-2026-12-24-at-5.32.27-AM-Kothu-Parotta.jpeg",
                    "Madurai Kothu Parotta",
                ),
                (
                    "Ghee-Roast-Dosa-Recipe-Crispy-Paper-Dosa-V3.webp",
                    "Ghee Roast Dosa",
                ),
                (
                    "WhatsApp-Image-2026-12-24-at-5.42.20-AM-Chettinad-Chicken.jpeg",
                    "Chettinad Chicken",
                ),
            )
            connection.executemany(
                "UPDATE products SET image = ? WHERE name = ?",
                local_images,
            )
