import random
import time

from flask import Flask, jsonify
from prometheus_client import Counter, Gauge, Histogram, generate_latest

app = Flask(__name__)


# Counter: only increases
REQUEST_COUNT = Counter(
    "demo_http_requests_total",
    "Total number of HTTP requests",
    ["endpoint", "method", "status"]
)


# Gauge: can increase or decrease
ACTIVE_USERS = Gauge(
    "demo_active_users",
    "Current number of active users"
)


# Histogram: measures request duration
REQUEST_DURATION = Histogram(
    "demo_request_duration_seconds",
    "Time taken to process a request",
    ["endpoint"]
)


@app.route("/")
def home():
    start_time = time.time()

    ACTIVE_USERS.set(random.randint(10, 100))

    REQUEST_COUNT.labels(
        endpoint="/",
        method="GET",
        status="200"
    ).inc()

    REQUEST_DURATION.labels(
        endpoint="/"
    ).observe(time.time() - start_time)

    return """
    <h1>Prometheus Demo Application</h1>

    <p>The application is running.</p>

    <ul>
        <li><a href="/api/products">Products API</a></li>
        <li><a href="/api/orders">Orders API</a></li>
        <li><a href="/error">Generate Error</a></li>
        <li><a href="/metrics">Application Metrics</a></li>
    </ul>
    """


@app.route("/api/products")
def products():
    start_time = time.time()

    # Simulate processing time
    time.sleep(random.uniform(0.1, 0.8))

    REQUEST_COUNT.labels(
        endpoint="/api/products",
        method="GET",
        status="200"
    ).inc()

    REQUEST_DURATION.labels(
        endpoint="/api/products"
    ).observe(time.time() - start_time)

    return jsonify(
        {
            "products": [
                {"id": 1, "name": "Laptop", "price": 75000},
                {"id": 2, "name": "Phone", "price": 30000}
            ]
        }
    )


@app.route("/api/orders")
def orders():
    start_time = time.time()

    time.sleep(random.uniform(0.2, 1.2))

    REQUEST_COUNT.labels(
        endpoint="/api/orders",
        method="GET",
        status="200"
    ).inc()

    REQUEST_DURATION.labels(
        endpoint="/api/orders"
    ).observe(time.time() - start_time)

    return jsonify(
        {
            "orders": [
                {"id": 101, "status": "completed"},
                {"id": 102, "status": "processing"}
            ]
        }
    )


@app.route("/error")
def generate_error():
    REQUEST_COUNT.labels(
        endpoint="/error",
        method="GET",
        status="500"
    ).inc()

    return jsonify(
        {
            "error": "This is a simulated application error"
        }
    ), 500


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": "text/plain; version=0.0.4"
    }


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )