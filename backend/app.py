from flask import Flask, jsonify
import requests
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "mysqldb"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "123456"),
        database=os.environ.get("DB_NAME", "crypto_db")
    )

def init_db():
    for i in range(10):
        try:
            db = get_db()
            cursor = db.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS prices (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    coin VARCHAR(50),
                    price FLOAT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            db.commit()
            cursor.close()
            db.close()
            print("DB initialized!")
            return
        except Exception as e:
            print(f"Waiting for DB... {e}")
            time.sleep(3)

@app.route("/prices")
def prices():
    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        )
        data = response.json()
        btc_price = data["bitcoin"]["usd"]

        db = get_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO prices (coin, price) VALUES (%s, %s)", ("bitcoin", btc_price))
        db.commit()
        cursor.close()
        db.close()
        saved = True
    except Exception as e:
        print(f"Error: {e}")
        btc_price = "N/A"
        saved = False

    return jsonify({"bitcoin": btc_price, "saved": saved})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001)