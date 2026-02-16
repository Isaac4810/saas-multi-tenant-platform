# Multi-Tenant SaaS Platform using Docker and Kubernetes

This project demonstrates a multi-tenant SaaS architecture deployed using Docker and Kubernetes.

## Features

- Containerized application using Docker
- Kubernetes orchestration using Minikube
- Multi-tenant deployment using namespaces
- Resource isolation using Kubernetes limits
- CI/CD pipeline configuration using GitHub Actions

## Architecture

Each tenant runs in its own Kubernetes namespace with separate deployments and replicas.

## Technologies Used

- Docker
- Kubernetes
- Minikube
- Python Flask
- GitHub Actions

## How to Run

Build Docker image:

docker build -t saas-app .

Deploy tenant-a:

kubectl apply -f deployment.yaml

Deploy tenant-b:

kubectl apply -f deployment-tenant-b.yaml

Check pods:

kubectl get pods -A

## Author

Capstone Project – SaaSify Platform