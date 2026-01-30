from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

request_counter = metrics.counter(
    "hello_requests_total",
    "Total requests to /hello",
    labels={"status": lambda r: r.status_code}
)

@app.route("/hello")
@request_counter
def hello():
    return {"message": ":>"}, 200

@app.route("/error")
@request_counter
def error():
    return {"error": ":<"}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
