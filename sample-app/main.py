from flask import Flask, request, Response
import time
import random
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Summary, Counter, Histogram, REGISTRY

app = Flask(__name__)

# Create metrics
REQUEST_COUNT = Counter('app_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'HTTP Request Latency', ['endpoint'])

@app.route('/')
def hello():
    start_time = time.time()
    
    # Simulate some work
    time.sleep(random.uniform(0.1, 0.5))
    
    REQUEST_COUNT.labels(method='GET', endpoint='/', http_status=200).inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(time.time() - start_time)
    
    return "Hello, DevOps Monitoring System!"

@app.route('/slow')
def slow():
    start_time = time.time()
    
    # Simulate a slow request
    time.sleep(random.uniform(1.0, 3.0))
    
    REQUEST_COUNT.labels(method='GET', endpoint='/slow', http_status=200).inc()
    REQUEST_LATENCY.labels(endpoint='/slow').observe(time.time() - start_time)
    
    return "This was a slow response."

@app.route('/error')
def error():
    REQUEST_COUNT.labels(method='GET', endpoint='/error', http_status=500).inc()
    return "Something went wrong!", 500

@app.route('/metrics')
def metrics():
    return Response(generate_latest(REGISTRY), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    # Start the Flask app
    app.run(host='0.0.0.0', port=8000)
