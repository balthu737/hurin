from app import api

app = api()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)