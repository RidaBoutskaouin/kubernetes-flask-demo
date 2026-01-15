from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
from datetime import datetime
import os

app = Flask(__name__)
metrics = PrometheusMetrics(app)

# Get pod name from environment (K8s will set this)
POD_NAME = os.getenv('POD_NAME', 'unknown')
NODE_NAME = os.getenv('NODE_NAME', 'unknown')

@app.route('/')
def home():
    return jsonify({
        'message': 'Hello from Kubernetes!',
        'pod': POD_NAME,
        'node': NODE_NAME,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/info')
def info():
    return jsonify({
        'app': 'Flask on Kubernetes',
        'pod': POD_NAME,
        'node': NODE_NAME,
        'version': '2.0.0'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)