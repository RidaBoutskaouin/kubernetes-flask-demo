# Kubernetes Flask Deployment with Auto-Scaling

Production-grade Kubernetes deployment featuring load balancing, auto-scaling, zero-downtime updates, and Prometheus monitoring integration.

## 🎯 What This Does

- **Kubernetes Orchestration:** Deploys Flask application with 3 replicas across K3s cluster
- **Load Balancing:** Distributes traffic evenly across multiple pods
- **Auto-Scaling:** Horizontal Pod Autoscaler (HPA) scales from 3-10 pods based on CPU
- **Self-Healing:** Automatically restarts failed pods
- **Zero-Downtime Updates:** Rolling deployments without service interruption
- **Prometheus Integration:** Exposes application metrics for monitoring

## 🏗️ Architecture
```
Internet
    ↓
LoadBalancer Service (Port 80)
    ↓
    ├─→ Pod 1 (Flask v1.0.0)
    ├─→ Pod 2 (Flask v1.0.0)  ← Load balanced traffic
    └─→ Pod 3 (Flask v1.0.0)
         ↓
    Prometheus scrapes /metrics
         ↓
    Grafana visualizes dashboards
```

### Components

- **K3s:** Lightweight Kubernetes distribution
- **Flask App:** Python web application with 3 endpoints
- **Deployment:** Manages 3 replica pods with health checks
- **Service:** LoadBalancer exposing pods on port 80
- **HPA:** Auto-scales pods when CPU > 70%
- **Prometheus Exporter:** Built-in metrics endpoint

## 📊 Features

### High Availability
- ✅ Multiple replicas (default: 3)
- ✅ Automatic pod restart on failure
- ✅ Health checks (liveness & readiness probes)
- ✅ Load balancing across all pods

### Auto-Scaling
- ✅ CPU-based horizontal scaling
- ✅ Min: 3 pods, Max: 10 pods
- ✅ Target: 70% CPU utilization
- ✅ Automatic scale-up and scale-down

### Zero-Downtime Deployments
- ✅ Rolling updates (one pod at a time)
- ✅ Health checks before traffic routing
- ✅ Automatic rollback on failure
- ✅ Version tracking

### Observability
- ✅ Prometheus metrics endpoint (`/metrics`)
- ✅ Request rate, response time, status codes
- ✅ Pod and node information in responses
- ✅ Integration with existing monitoring stack

## 🚀 Quick Start

### Prerequisites

- Linux server (tested on Ubuntu 24)
- Docker installed
- Docker Hub account
- K3s installed
- Prometheus + Grafana (optional, for monitoring)

### Installation

**1. Clone the repository:**
```bash
git clone <your-repo-url>
cd kubernetes-flask-demo
```

**2. Build and push Docker image:**
```bash
docker build -t YOUR-DOCKERHUB-USERNAME/flask-k8s:v1 .
docker push YOUR-DOCKERHUB-USERNAME/flask-k8s:v1
```

**3. Update image in deployment:**
Edit `k8s/deployment.yaml` and replace `ridaboutskaouin/flask-k8s:v1` with your image.

**4. Deploy to Kubernetes:**
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
```

**5. Verify deployment:**
```bash
kubectl get pods
kubectl get services
kubectl get hpa
```

**6. Access the application:**
```bash
# Get the NodePort
kubectl get services

# Access via browser
http://YOUR-SERVER-IP:NODEPORT
```

## 📡 API Endpoints

### `GET /`
Returns welcome message with pod and node information.

**Response:**
```json
{
  "message": "Hello from Kubernetes!",
  "pod": "flask-app-78c58d58b7-d58bt",
  "node": "ridv",
  "timestamp": "2026-01-15T15:30:00"
}
```

### `GET /health`
Health check endpoint (used by Kubernetes probes).

**Response:**
```json
{
  "status": "healthy"
}
```

### `GET /info`
Application information.

**Response:**
```json
{
  "app": "Flask on Kubernetes",
  "pod": "flask-app-78c58d58b7-d58bt",
  "node": "ridv",
  "version": "1.0.0"
}
```

### `GET /metrics`
Prometheus metrics endpoint (automatically exposed).

## 🔧 Kubernetes Operations

### View Resources
```bash
# List all pods
kubectl get pods

# Describe a pod
kubectl describe pod <pod-name>

# View pod logs
kubectl logs <pod-name>

# View deployment status
kubectl get deployments
```

### Scaling
```bash
# Manual scale to 5 pods
kubectl scale deployment flask-app --replicas=5

# Check HPA status
kubectl get hpa

# Describe HPA
kubectl describe hpa flask-hpa
```

### Rolling Updates
```bash
# Build new version
docker build -t YOUR-USERNAME/flask-k8s:v2 .
docker push YOUR-USERNAME/flask-k8s:v2

# Update deployment
kubectl set image deployment/flask-app flask=YOUR-USERNAME/flask-k8s:v2

# Watch rollout
kubectl rollout status deployment/flask-app

# Rollback if needed
kubectl rollout undo deployment/flask-app
```

### Testing Self-Healing
```bash
# Delete a pod
kubectl delete pod <pod-name>

# Watch Kubernetes recreate it
kubectl get pods -w
```

## 📈 Prometheus Integration

### Configure Prometheus

Add to `prometheus/prometheus.yml`:
```yaml
scrape_configs:
  - job_name: 'kubernetes-flask-app'
    static_configs:
      - targets: ['YOUR-SERVER-IP:NODEPORT']
        labels:
          instance: 'flask-k8s-cluster'
```

### Available Metrics

- `flask_http_request_total` - Total HTTP requests
- `flask_http_request_duration_seconds` - Request duration
- `flask_http_request_duration_seconds_sum` - Total request time
- `flask_http_request_duration_seconds_count` - Request count

### Grafana Queries

**Requests per minute:**
```promql
rate(flask_http_request_total[1m]) * 60
```

**Average response time:**
```promql
rate(flask_http_request_duration_seconds_sum[1m]) / rate(flask_http_request_duration_seconds_count[1m])
```

**HTTP status codes:**
```promql
sum by(status) (rate(flask_http_request_total[1m]))
```

## 📂 Project Structure
```
kubernetes-flask-demo/
├── k8s/
│   ├── deployment.yaml      # Deployment with 3 replicas
│   ├── service.yaml         # LoadBalancer service
│   └── hpa.yaml            # Horizontal Pod Autoscaler
├── app/
│   ├── main.py             # Flask application
│   └── requirements.txt    # Python dependencies
├── Dockerfile              # Container image definition
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🛠️ Tech Stack

- **Kubernetes:** K3s v1.34 (lightweight Kubernetes)
- **Application:** Python 3.11 + Flask 3.0
- **Container:** Docker
- **Monitoring:** Prometheus Flask Exporter
- **Web Server:** Gunicorn (2 workers)
- **Registry:** Docker Hub

## 📊 What This Demonstrates

✓ **Container orchestration** with Kubernetes  
✓ **High availability** with multiple replicas  
✓ **Auto-scaling** based on resource utilization  
✓ **Self-healing** infrastructure  
✓ **Zero-downtime deployments** with rolling updates  
✓ **Service discovery** and load balancing  
✓ **Health checks** (liveness and readiness probes)  
✓ **Resource management** (CPU/memory limits)  
✓ **Application monitoring** with Prometheus  
✓ **Production-ready deployment** practices  

## 🧪 Testing

### Load Testing

Generate traffic to test load balancing:
```bash
# Simple load test
for i in {1..100}; do 
  curl http://YOUR-SERVER-IP:NODEPORT
done

# Continuous load (test auto-scaling)
while true; do 
  curl http://YOUR-SERVER-IP:NODEPORT > /dev/null 2>&1
done
```

Watch pods scale:
```bash
kubectl get hpa -w
```

### Verify Load Balancing
```bash
# Make multiple requests
for i in {1..10}; do 
  curl http://YOUR-SERVER-IP:NODEPORT | grep pod
done
```

You should see different pod names, proving load balancing is working.

## 🔒 Security Considerations

- **Resource Limits:** CPU and memory limits prevent resource exhaustion
- **Health Checks:** Automatic restart of unhealthy pods
- **Non-Root User:** Container runs as non-privileged user (production best practice)
- **Image Registry:** Use private registries in production
- **Network Policies:** Consider adding network policies to restrict pod communication

## 🚧 Troubleshooting

### Pods not starting
```bash
# Check pod status
kubectl get pods

# View pod events
kubectl describe pod <pod-name>

# Check logs
kubectl logs <pod-name>
```

### Service not accessible
```bash
# Verify service
kubectl get services

# Check endpoints
kubectl get endpoints

# Test from within cluster
kubectl run -it --rm debug --image=busybox --restart=Never -- wget -O- http://flask-service
```

### HPA not scaling
```bash
# Check metrics server
kubectl top nodes
kubectl top pods

# If metrics not available, install metrics-server
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
```

### Image pull errors
```bash
# Make sure image is public on Docker Hub
# Or add imagePullSecrets for private registries
```

## 🚀 Production Enhancements

For production deployment, consider:

1. **Ingress Controller:**
   - Use Nginx Ingress or Traefik
   - Add TLS/HTTPS support
   - Custom domain names

2. **Persistent Storage:**
   - Add PersistentVolumes for stateful data
   - Use StorageClasses

3. **ConfigMaps & Secrets:**
   - Externalize configuration
   - Secure sensitive data

4. **Namespaces:**
   - Separate environments (dev/staging/prod)
   - Resource quotas per namespace

5. **Multi-Node Cluster:**
   - Add worker nodes for true HA
   - Pod anti-affinity rules

6. **Service Mesh:**
   - Istio or Linkerd for advanced traffic management
   - mTLS between services

7. **GitOps:**
   - ArgoCD or Flux for deployment automation
   - Infrastructure as Code

## 📚 Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [K3s Documentation](https://docs.k3s.io/)
- [Prometheus Flask Exporter](https://github.com/rycus86/prometheus_flask_exporter)
- [Kubernetes Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/)

## 👨‍💻 Author

**Rida Boutskaouin** - DevOps & Cloud Engineering Student  
Master's at École PMN, Paris

## 📝 License

MIT License