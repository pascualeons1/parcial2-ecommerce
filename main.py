from flask import Flask, jsonify
import os
import pymysql

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({
        "message": "ecommerce api funcionando",
        "service": "cloud run"
    })

@app.get("/db-check")
def db_check():
    conn = pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASS"],
        database=os.environ["DB_NAME"],
        connect_timeout=5
    )
    with conn.cursor() as cur:
        cur.execute("SELECT NOW()")
        result = cur.fetchone()
    conn.close()
    return jsonify({"db_time": str(result[0])})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
