# Track 8: Kubernetes (Days 36–40)

## Mac Local Cluster Setup
```sh
brew install colima docker kubectl
colima start --kubernetes
kubectl get nodes
```

## Core Objects
- **Pod**: smallest deployable unit (1+ tightly coupled containers)
- **Deployment**: manages Pod replicas and zero-downtime rolling updates
- **Service**: stable DNS name + virtual IP routing traffic to Pods via label `selector:`
- **ConfigMap / Secret**: decouple configuration from container images

## Essential `kubectl` Debugging Loop
```sh
kubectl apply -f exercises/08_kubernetes/
kubectl get pods -o wide
kubectl describe pod <pod-name>
kubectl logs <pod-name>
```
