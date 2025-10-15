import sqlite3
import os


DB_NAME = "ecommerce.db"

# creating new db if not existing #
def ensure_db_created():
    if not os.path.exists(DB_NAME):
        print("Creating new database:", DB_NAME)
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()

        # Create tables
        cur.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        );
        """)

        cur.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            stock INTEGER DEFAULT 0,
            image_url TEXT
        );
        """)

        cur.execute("""
        CREATE TABLE cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER DEFAULT 1,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        );
        """)

        #  sample data ##########################

        # T-Shirts
        cur.execute("""
            INSERT INTO products (name, description, price, stock, image_url)
            VALUES 
            ('T-Shirt', 'Cotton T-Shirt', 19.99, 100, 'https://www.allamericanclothing.com/cdn/shop/products/Heavyweight-100_-Cotton-T-Shirts-with-Pocket---Made-in-USA-Bayside-1651086371_1200x.jpg?v=1746112274'),
            ('T-Shirt', 'Red Cotton T-Shirt', 21.99, 80, 'https://ethicalschoolwear.com/cdn/shop/files/red-cotton-classic-fit-ethical-work-uniform-t-shirt.png?v=1756239166'),
            ('T-Shirt', 'Blue Sport T-Shirt', 22.99, 90, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTmOzW6JV1wPWt4Ho8jB9T8QlaxWu1EYsXkyA&s'),
            ('T-Shirt', 'Graphic Print T-Shirt', 24.99, 70, 'https://store.moma.org/cdn/shop/files/35e870cb-4f4e-4bd0-b040-9dae881396a5_3072.jpg?v=1751312386'),
            ('T-Shirt', 'Long Sleeve T-Shirt', 25.99, 60, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQxvMFyutyoXaslyfkeTqUaGprnuITDbX9STw&s');
        """)

        # Hoodies
        cur.execute("""
            INSERT INTO products (name, description, price, stock, image_url)
            VALUES
            ('Hoodie', 'Warm fleece hoodie with front pocket', 39.99, 50, 'https://i5.walmartimages.com/seo/Fleece-Hoodies-Men-Fuzzy-Sherpa-Pullover-Hoodie-Sweatshirts-Long-Sleeve-Sport-Front-Pocket-Military-Fall-Outwear-Winter-Hooded-Jakcet-Winter-Warm-Swe_05aeef4f-c0f7-413f-ac9c-5bd52f4e71ec.dad97d755baa552c8f8d729d0e2246e8.jpeg?odnHeight=768&odnWidth=768&odnBg=FFFFFF'),
            ('Hoodie', 'Red Hoodie with Zipper', 42.99, 40, 'https://www.harringtonjacketstore.co.uk/cdn/shop/products/red_57627692-7658-4df4-a030-609a83475e94_1024x1024.jpg?v=1619099285'),
            ('Hoodie', 'Blue Pullover Hoodie', 41.99, 35, 'https://avecsport.com/images/thumbs/0022074_focus-oth-tech-hoodie-royal.jpeg'),
            ('Hoodie', 'Black Graphic Hoodie', 45.99, 30, 'https://academymuseumstore.org/cdn/shop/files/97c33a52-1027-47c5-b839-bb7ca8cb2faf.jpg?v=1756246804'),
            ('Hoodie', 'Sport Hoodie with Logo', 44.99, 25, 'https://cdn-images.farfetch-contents.com/20/01/33/21/20013321_50303879_600.jpg');
        """)

        # Jeans
        cur.execute("""
            INSERT INTO products (name, description, price, stock, image_url)
            VALUES
            ('Jeans', 'Slim fit blue denim jeans', 49.99, 75, 'https://vader-prod.s3.amazonaws.com/1722612270-mhl-052224-jeans-eddie-bauer1482-66acfa052e0a8.jpg'),
            ('Jeans', 'Regular fit black jeans', 52.99, 60, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTY8zNDRcDyB-sTqfaJPHz72mwbBCVDjWt3Bg&s'),
            ('Jeans', 'Ripped blue jeans', 55.99, 50, 'https://lilbeatz.com/wp-content/uploads/2023/05/Classic-Ripped-Skinny-Jeans-Blue-Boys-Front.jpg'),
            ('Jeans', 'Stretch slim jeans', 53.99, 65, 'https://oldnavy.gap.com/webcontent/0052/539/126/cn52539126.jpg'),
            ('Jeans', 'High-waist skinny jeans', 57.99, 40, 'https://www.theoutnet.com/variants/images/1647597303409406/F/w1020_q80.jpg');
        """)

        # Sneakers
        cur.execute("""
            INSERT INTO products (name, description, price, stock, image_url)
            VALUES
            ('Sneakers', 'Comfortable running shoes', 69.99, 120, 'https://martinvalen.com/27408-mv_large_default/chunky-sneakers-shoes-all-black.jpg'),
            ('Sneakers', 'White Casual Sneakers', 74.99, 100, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQEdCs-tHeLMiypbniQElmBdfL6m8jK54KQtg&s'),
            ('Sneakers', 'Black Sport Sneakers', 79.99, 90, 'https://abrosshoes.com/cdn/shop/files/Black_0001_000A2970.jpg?v=1756296587&width=2048'),
            ('Sneakers', 'Red Training Sneakers', 77.99, 80, 'https://www.hockeystickman.ca/cdn/shop/files/Photo2024-09-04_44142PM.jpg?v=1726059947'),
            ('Sneakers', 'Blue Running Sneakers', 76.99, 85, 'https://i5.walmartimages.com/seo/Under-Armour-Men-s-Surge-3-Breathable-Mesh-Running-Shoe-Sonar-Blue-Halo-Gray-9_b2ceef90-0bee-40b7-b09e-69c92c3a7e6c.51335a1c20aebb044fdb5c00a9cbbe32.jpeg');
        """)

        # Caps
        cur.execute("""
            INSERT INTO products (name, description, price, stock, image_url)
            VALUES
            ('Cap', 'Adjustable baseball cap', 14.99, 200, 'https://contents.mediadecathlon.com/p2422676/k$d6adb763161e7c134034b395cbc56339/cap-travel-500-trucker-dark-blue.jpg'),
            ('Cap', 'Red Baseball Cap', 16.99, 180, 'https://i5.walmartimages.com/seo/Plain-Baseball-Cap-Blank-Hat-with-Solid-Color-and-Adjustable-Red_10bbb286-a4e9-41b2-aae3-9c329a82cbc0_1.4db764d07919e2d2258c3a6cb692547c.jpeg'),
            ('Cap', 'Sport Cap', 15.99, 150, 'https://m.media-amazon.com/images/I/61e76Sqpg3L._UF1000,1000_QL80_.jpg'),
            ('Cap', 'Blue Trucker Cap', 17.99, 130, 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeJTpRyXfs88W3CTvLTJVc2LhGjkpRGxtv4Q&s'),
            ('Cap', 'Black Adjustable Cap', 16.49, 140, 'https://assets.adidas.com/images/w_1880,f_auto,q_auto/d5d4867a142b4c07815f88036d9840cc_9366/JE5654_01_00_standard.jpg');
        """)

##############################################


        conn.commit()
        conn.close()
        print("Database created successfully.")
    else:
        print("Database already exists, skipping creation.")

# db connecting function #
def open_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory=sqlite3.Row
    return conn


if __name__ == "__main__":
    ensure_db_created()
