# Kubernetes Local Deployment Guide

## Prerequisites
- Minikube installed
- kubectl installed

## Quick Start

1. **Start Minikube**
   ```bash
   minikube start
   ```

2. **Enable Ingress (Optional)**
   ```bash
   minikube addons enable ingress
   ```

3. **Deploy the platform**
   ```bash
   kubectl apply -f kubernetes/namespace.yaml
   kubectl apply -f kubernetes/configmap.yaml
   kubectl apply -f kubernetes/manifests/
   ```

4. **Verify Pods**
   ```bash
   kubectl get pods -n grocery-platform
   ```

5. **Access the Frontend**
   ```bash
   minikube service frontend-service -n grocery-platform
   ```

## Troubleshooting
- If pods are in `ImagePullBackOff`, you need to load the docker images into minikube:
  ```bash
  minikube image load grocery-user-service:latest
  # repeat for other images
  ```
