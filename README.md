# k8s-aws-platform

A production-style DevOps pet project demonstrating automated deployment of a containerized microservice to **AWS EKS** using **Terraform**, **Jenkins CI/CD**, and **Kubernetes**.

---

## 🏗️ Architecture

```
GitHub Push
    │
    ▼
Jenkins Pipeline
    ├── Test (pytest)
    ├── Docker Build
    ├── Push → AWS ECR
    └── Deploy → AWS EKS
                    │
              ┌─────┴──────┐
          Namespace: app    HPA (2–5 pods)
              │
          Deployment
          (2 replicas)
              │
           Service
        (LoadBalancer)
              │
           Internet
```

## 📁 Project Structure

```
k8s-aws-platform/
├── app/
│   ├── app.py              # Flask microservice
│   ├── requirements.txt
│   └── Dockerfile
├── terraform/
│   ├── main.tf             # VPC + EKS + ECR
│   ├── variables.tf
│   ├── outputs.tf
│   └── locals.tf
├── k8s/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── hpa.yaml
└── jenkins/
    └── Jenkinsfile
```

## ⚙️ Stack

| Tool        | Purpose                          |
|-------------|----------------------------------|
| Terraform   | Provision VPC, EKS, ECR on AWS   |
| AWS EKS     | Managed Kubernetes cluster       |
| AWS ECR     | Docker image registry            |
| Jenkins     | CI/CD pipeline                   |
| Kubernetes  | Container orchestration          |
| Docker      | App containerization             |
| Flask       | Lightweight Python microservice  |

---

## 🚀 Quick Start

### Prerequisites

- AWS CLI configured (`aws configure`)
- Terraform >= 1.5
- kubectl
- Docker
- Jenkins with plugins: `Pipeline`, `AWS Steps`, `Git`

### 1. Provision Infrastructure

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

Note the outputs — you'll need `ecr_repository_url` and `cluster_name`.

### 2. Configure Jenkins

Add these credentials in Jenkins → Manage Credentials:

| ID                      | Type             | Value                        |
|-------------------------|------------------|------------------------------|
| `aws-jenkins-credentials` | AWS Credentials  | IAM key with EKS/ECR access  |
| `ECR_REPO_URL`          | Secret text      | ECR repo URL from tf output  |

### 3. Create Pipeline Job

1. New Item → Pipeline
2. Pipeline script from SCM → Git → your repo
3. Script path: `jenkins/Jenkinsfile`
4. Save & Build Now

### 4. Verify Deployment

```bash
# Update kubeconfig
aws eks update-kubeconfig --region us-east-1 --name k8s-aws-platform-cluster

# Check pods
kubectl get pods -n app

# Get LoadBalancer URL
kubectl get svc app -n app
```

---

## 🔁 CI/CD Flow

```
git push → Jenkins triggered
    ├── [Test]    pytest (skipped if no tests)
    ├── [Build]   docker build -t <ecr>:<build_num>
    ├── [Push]    ECR login → docker push
    ├── [Deploy]  kubectl apply + rollout status
    └── [Smoke]   curl /health via LB URL
```

---

## 🧹 Teardown

```bash
cd terraform
terraform destroy
```

---

## 📌 Notes

- NAT Gateway is set to `single_nat_gateway = true` to minimize AWS costs for a pet project.
- ECR lifecycle policy retains only the last 10 images.
- HPA scales between 2 and 5 pods based on CPU utilization (70% threshold).
- To add a proper S3 backend for Terraform state, uncomment the `backend "s3"` block in `main.tf`.
