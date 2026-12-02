
from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
import redis, os

app = Flask(__name__)

# Prometheus monitoring
metrics = PrometheusMetrics(app)

# Redis connection
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379)

@app.route("/")
def home():
    count = r.incr("visits")
    return f"Hello from Docker! Visits: {count}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
