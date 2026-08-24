from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import os

app = Flask(__name__)
CORS(app)


# MySQL connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3307")),
        user=os.getenv("DB_USER", "nimbus"),
        password=os.getenv("DB_PASSWORD", "nimbus123"),
        database=os.getenv("DB_NAME", "nimbuscart")
    )


# Create the products table automatically
def initialize_database():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            price DECIMAL(10, 2) NOT NULL,
            stock INT NOT NULL
        )
    """)

    connection.commit()

    cursor.close()
    connection.close()


# Health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Get all products
@app.route("/api/items", methods=["GET"])
def get_items():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(products), 200


# Add a product
@app.route("/api/items", methods=["POST"])
def add_item():

    data = request.get_json()

    name = data.get("name")
    price = data.get("price")
    stock = data.get("stock")

    if not name or price is None or stock is None:
        return jsonify({
            "error": "name, price and stock are required"
        }), 400

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO products (name, price, stock)
        VALUES (%s, %s, %s)
    """, (name, price, stock))

    connection.commit()

    product_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({
        "id": product_id,
        "name": name,
        "price": price,
        "stock": stock
    }), 201


# Update a product
@app.route("/api/items/<int:item_id>", methods=["PUT"])
def update_item(item_id):

    data = request.get_json()

    name = data.get("name")
    price = data.get("price")
    stock = data.get("stock")

    if not name or price is None or stock is None:
        return jsonify({
            "error": "name, price and stock are required"
        }), 400

    connection = get_db_connection()
    cursor = connection.cursor()

    # Check if product exists
    cursor.execute(
        "SELECT id FROM products WHERE id = %s",
        (item_id,)
    )

    product = cursor.fetchone()

    if not product:
        cursor.close()
        connection.close()

        return jsonify({
            "error": "Product not found"
        }), 404

    # Update product
    cursor.execute("""
        UPDATE products
        SET name = %s, price = %s, stock = %s
        WHERE id = %s
    """, (name, price, stock, item_id))

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "id": item_id,
        "name": name,
        "price": price,
        "stock": stock
    }), 200


# Delete a product
@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    # Check if product exists
    cursor.execute(
        "SELECT id FROM products WHERE id = %s",
        (item_id,)
    )

    product = cursor.fetchone()

    if not product:
        cursor.close()
        connection.close()

        return jsonify({
            "error": "Product not found"
        }), 404

    # Delete product
    cursor.execute(
        "DELETE FROM products WHERE id = %s",
        (item_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Product deleted successfully",
        "id": item_id
    }), 200


if __name__ == "__main__":

    initialize_database()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
