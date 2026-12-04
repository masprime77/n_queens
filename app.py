# Web entry point: serves the page and exposes the solver as a JSON API.

from flask import Flask, jsonify, request

from service import NQueensService

app = Flask(__name__)
service = NQueensService()


@app.get("/")
def index():
    # send the display page
    return app.send_static_file("index.html")


@app.get("/api/solve")
def solve():
    # read ?size=N&index=K, run the service, return JSON (400 on bad input)
    try:
        size = int(request.args.get("size", 8))
        index = int(request.args.get("index", 0))
        return jsonify(service.solve(size, index))
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(port=8000)
