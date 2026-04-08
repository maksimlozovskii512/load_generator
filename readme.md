# Kubernetes Load Generator

Provides a simple python load generator that runs inside a Kubernetes cluster (Minikube in this case) to continuously send HTTP requests to a target service.

## Prerequisites

- Minikube
- kubectl 
- Docker 

Start Minikube:

```bash
minikube start
```

Set Docker environment to Minikube:

```bash
eval $(minikube docker-env)
```

## Build Docker Image

Build the image inside Minikube:

```bash
docker build -t load-generator:latest .
```

Verify image exists:

```bash
docker images
```

## Kubernetes Deployment

Edit deployment.yaml file to set the target service and adjust concurrency by editing deployment args:

- `"http://<service-to-target>.default.svc.cluster.local:80/"`
- `-c` controls number of concurrent workers per pod

Apply deployment:

```bash
kubectl apply -f deployment.yaml
```

## Scaling Load

Increase replicas:

```bash
kubectl scale deployment load-generator --replicas=5
```

## Monitoring

Check pod status:

```bash
kubectl get pods
```

View logs:

```bash
kubectl logs -l app=load-generator
```

## Stopping the script

Remove deployment:

```bash
kubectl delete deployment load-generator
```