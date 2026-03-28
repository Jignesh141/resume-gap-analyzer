# Deployment Guide - Resume Gap Analyzer Backend

This guide covers deployment strategies for the Resume Gap Analyzer backend in different environments.

## Table of Contents

1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Kubernetes Deployment](#kubernetes-deployment)
4. [AWS Deployment](#aws-deployment)
5. [Environment Configuration](#environment-configuration)
6. [Monitoring and Logging](#monitoring-and-logging)

---

## Local Development

### Prerequisites

- Java 17 JDK
- Maven 3.9.0+
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Build the project**
   ```bash
   mvn clean install
   ```

3. **Run locally**
   ```bash
   ./run-local.sh
   # or
   mvn spring-boot:run -Dspring-boot.run.arguments="--spring.profiles.active=dev"
   ```

4. **Access the application**
   - API: http://localhost:8080/api
   - Swagger UI: http://localhost:8080/swagger-ui.html
   - Health: http://localhost:8080/api/health

### Development with Docker Compose

```bash
# Start both backend and NLP service
docker-compose up --build

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

---

## Docker Deployment

### Building the Docker Image

```bash
# Build the image
docker build -t resume-gap-analyzer:1.0.0 .

# Tag for registry (optional)
docker tag resume-gap-analyzer:1.0.0 myregistry.azurecr.io/resume-gap-analyzer:1.0.0
```

### Running the Container

#### Basic Run
```bash
docker run -p 8080:8080 \
  -e NLP_SERVICE_URL=http://nlp-service:8000 \
  -e SPRING_PROFILES_ACTIVE=prod \
  resume-gap-analyzer:1.0.0
```

#### With Volume Mounts for Logs
```bash
mkdir -p logs

docker run -p 8080:8080 \
  -v $(pwd)/logs:/app/logs \
  -e NLP_SERVICE_URL=http://nlp-service:8000 \
  -e SPRING_PROFILES_ACTIVE=prod \
  resume-gap-analyzer:1.0.0
```

#### With Health Check
```bash
docker run -p 8080:8080 \
  -e NLP_SERVICE_URL=http://nlp-service:8000 \
  --health-cmd='curl -f http://localhost:8080/api/health || exit 1' \
  --health-interval=30s \
  --health-timeout=10s \
  --health-retries=3 \
  resume-gap-analyzer:1.0.0
```

### Docker Compose

See `docker-compose.yml` for complete orchestration setup.

### Environment Variables for Docker

| Variable | Default | Description |
|----------|---------|-------------|
| `SERVER_PORT` | 8080 | Server port |
| `NLP_SERVICE_URL` | http://nlp-service:8000 | NLP service URL |
| `SPRING_PROFILES_ACTIVE` | prod | Active Spring profile |
| `JAVA_OPTS` | -Xms256m -Xmx512m | JVM options |

---

## Kubernetes Deployment

### Prerequisites

- Kubernetes cluster (1.24+)
- kubectl CLI
- Docker registry access
- Helm (optional, for templating)

### Kubernetes Manifests

#### Namespace
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: resume-analyzer
```

#### ConfigMap
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: resume-analyzer-config
  namespace: resume-analyzer
data:
  nlp-service-url: "http://nlp-service:8000"
  spring-profiles: "prod"
```

#### Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: resume-gap-analyzer
  namespace: resume-analyzer
spec:
  replicas: 3
  selector:
    matchLabels:
      app: resume-gap-analyzer
  template:
    metadata:
      labels:
        app: resume-gap-analyzer
    spec:
      containers:
      - name: backend
        image: myregistry.azurecr.io/resume-gap-analyzer:1.0.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8080
          name: http
        env:
        - name: NLP_SERVICE_URL
          valueFrom:
            configMapKeyRef:
              name: resume-analyzer-config
              key: nlp-service-url
        - name: SPRING_PROFILES_ACTIVE
          valueFrom:
            configMapKeyRef:
              name: resume-analyzer-config
              key: spring-profiles
        - name: JAVA_OPTS
          value: "-Xms256m -Xmx512m -XX:+UseG1GC"

        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"

        livenessProbe:
          httpGet:
            path: /api/health
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
          timeoutSeconds: 5
          failureThreshold: 3

        readinessProbe:
          httpGet:
            path: /api/health
            port: 8080
          initialDelaySeconds: 10
          periodSeconds: 5
          timeoutSeconds: 3
          failureThreshold: 3

        volumeMounts:
        - name: logs
          mountPath: /app/logs

      volumes:
      - name: logs
        emptyDir: {}
```

#### Service
```yaml
apiVersion: v1
kind: Service
metadata:
  name: resume-gap-analyzer
  namespace: resume-analyzer
spec:
  selector:
    app: resume-gap-analyzer
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 8080
    protocol: TCP
    name: http
```

#### Ingress (Optional)
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: resume-analyzer-ingress
  namespace: resume-analyzer
spec:
  ingressClassName: nginx
  rules:
  - host: api.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: resume-gap-analyzer
            port:
              number: 80
```

### Deployment Commands

```bash
# Create namespace
kubectl create namespace resume-analyzer

# Apply ConfigMap
kubectl apply -f configmap.yaml

# Deploy application
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml

# Check deployment status
kubectl get deployments -n resume-analyzer
kubectl get pods -n resume-analyzer
kubectl get services -n resume-analyzer

# View logs
kubectl logs -n resume-analyzer -l app=resume-gap-analyzer
kubectl logs -n resume-analyzer -l app=resume-gap-analyzer -f  # tail logs

# Port forward for local testing
kubectl port-forward -n resume-analyzer svc/resume-gap-analyzer 8080:80

# Scale deployment
kubectl scale deployment resume-gap-analyzer -n resume-analyzer --replicas=5
```

### Helm Chart (Optional)

Create `Chart.yaml`:
```yaml
apiVersion: v2
name: resume-gap-analyzer
description: Resume Gap Analyzer Backend Helm Chart
version: 1.0.0
appVersion: 1.0.0
```

Create `values.yaml`:
```yaml
replicaCount: 3

image:
  repository: myregistry.azurecr.io/resume-gap-analyzer
  tag: 1.0.0
  pullPolicy: IfNotPresent

service:
  type: LoadBalancer
  port: 80
  targetPort: 8080

nlpServiceUrl: http://nlp-service:8000

resources:
  requests:
    memory: "256Mi"
    cpu: "250m"
  limits:
    memory: "512Mi"
    cpu: "500m"
```

Deploy with Helm:
```bash
helm install resume-analyzer ./resume-gap-analyzer-chart -n resume-analyzer
```

---

## AWS Deployment

### Option 1: AWS Elastic Container Service (ECS)

#### Task Definition
```json
{
  "family": "resume-gap-analyzer",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "123456789.dkr.ecr.us-east-1.amazonaws.com/resume-gap-analyzer:1.0.0",
      "portMappings": [
        {
          "containerPort": 8080,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "NLP_SERVICE_URL",
          "value": "http://nlp-service:8000"
        },
        {
          "name": "SPRING_PROFILES_ACTIVE",
          "value": "prod"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/resume-gap-analyzer",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      },
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:8080/api/health || exit 1"],
        "interval": 30,
        "timeout": 10,
        "retries": 3,
        "startPeriod": 40
      }
    }
  ],
  "executionRoleArn": "arn:aws:iam::123456789:role/ecsTaskExecutionRole"
}
```

### Option 2: AWS Elastic Beanstalk

1. **Build JAR**
   ```bash
   mvn clean package -DskipTests
   ```

2. **Create `.ebextensions` directory**
   ```bash
   mkdir -p .ebextensions
   ```

3. **Create configuration file `.ebextensions/01_java.config`**
   ```yaml
   option_settings:
     aws:autoscaling:asg:
       MinSize: 2
       MaxSize: 6
     aws:elasticbeanstalk:environment:process:default:
       HealthCheckPath: /api/health
       HealthyThreshold: 3
       UnhealthyThreshold: 3
     aws:elasticbeanstalk:cloudwatch:logs:
       StreamLogs: true
       DeleteOnTerminate: false
   ```

4. **Deploy**
   ```bash
   eb init -p "Java 17 running on 64bit Amazon Linux 2" resume-gap-analyzer
   eb create resume-gap-analyzer-env
   eb deploy
   ```

### Option 3: AWS App Runner

```bash
# Push image to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/resume-gap-analyzer:1.0.0

# Create App Runner service via AWS Console or CLI
aws apprunner create-service \
  --service-name resume-gap-analyzer \
  --source-configuration ImageRepository={ImageIdentifier=123456789.dkr.ecr.us-east-1.amazonaws.com/resume-gap-analyzer:1.0.0,ImageRepositoryType=ECR} \
  --instance-configuration Cpu=1024,Memory=2048
```

---

## Environment Configuration

### Development Profile (`application-dev.yml`)
```yaml
nlp.service.url: http://localhost:8000
nlp.service.timeout-seconds: 60
logging.level.com.resumeanalyzer: DEBUG
```

### Production Profile (`application-prod.yml`)
```yaml
nlp.service.url: http://nlp-service:8000
nlp.service.timeout-seconds: 30
nlp.service.retry-attempts: 3
logging.level.root: WARN
logging.file.name: /var/log/resume-analyzer.log
```

### Setting Active Profile

**Environment Variable**
```bash
export SPRING_PROFILES_ACTIVE=prod
```

**Command Line**
```bash
java -jar app.jar --spring.profiles.active=prod
```

**Docker**
```bash
docker run -e SPRING_PROFILES_ACTIVE=prod ...
```

**Kubernetes**
```yaml
env:
- name: SPRING_PROFILES_ACTIVE
  value: "prod"
```

---

## Monitoring and Logging

### Application Logs

**Local**
```bash
tail -f logs/resume-analyzer.log
```

**Docker**
```bash
docker logs -f container-id
```

**Kubernetes**
```bash
kubectl logs -f deployment/resume-gap-analyzer -n resume-analyzer
```

### Metrics and Monitoring

#### Using Prometheus (Optional)

Add dependency to `pom.xml`:
```xml
<dependency>
    <groupId>io.micrometer</groupId>
    <artifactId>micrometer-registry-prometheus</artifactId>
</dependency>
```

Access metrics at: `http://localhost:8080/actuator/prometheus`

#### Health Endpoint

```bash
curl http://localhost:8080/api/health
```

### Setting Up ELK Stack

For centralized logging, configure Logstash:
```conf
input {
  file {
    path => "/var/log/resume-analyzer.log"
    start_position => "beginning"
  }
}

output {
  elasticsearch {
    hosts => ["elasticsearch:9200"]
    index => "resume-analyzer-%{+YYYY.MM.dd}"
  }
}
```

---

## Scaling Considerations

### Horizontal Scaling

The application is stateless and can be scaled horizontally:
- Add more pod replicas in Kubernetes
- Increase task count in ECS
- Add more instances to load balancer

### Vertical Scaling

Increase resources per instance:
```yaml
resources:
  requests:
    memory: "512Mi"
    cpu: "500m"
  limits:
    memory: "1024Mi"
    cpu: "1000m"
```

### Load Balancing

Configure your load balancer to:
- Route traffic to `/api/health` for health checks
- Use sticky sessions if needed (usually not required for stateless service)
- Implement rate limiting at load balancer level

---

## Security Considerations

1. **Use HTTPS** in production
2. **Configure CORS** appropriately
3. **Add authentication** if needed (OAuth2, API keys)
4. **Scan dependencies** regularly
5. **Use private registries** for Docker images
6. **Implement network policies** in Kubernetes
7. **Regular security updates** for Java and dependencies

---

## Troubleshooting Deployments

### Pod not starting
```bash
kubectl describe pod <pod-name> -n resume-analyzer
kubectl logs <pod-name> -n resume-analyzer
```

### Service not accessible
```bash
kubectl get svc -n resume-analyzer
kubectl describe svc resume-gap-analyzer -n resume-analyzer
```

### NLP service connection issues
```bash
kubectl exec -it <pod-name> -n resume-analyzer -- curl http://nlp-service:8000/health
```

### Out of memory
Increase memory limits in deployment configuration and restart.

---

## Rollback Strategy

### Kubernetes
```bash
kubectl rollout history deployment/resume-gap-analyzer -n resume-analyzer
kubectl rollout undo deployment/resume-gap-analyzer -n resume-analyzer
```

### Docker Compose
```bash
# Keep previous images
docker-compose down
docker-compose up  # with previous image tag
```

---

## Backup and Disaster Recovery

While this is a stateless service, ensure:
1. Source code is backed up (Git)
2. Docker images are stored in registry with backup
3. Configuration is version controlled
4. Database state (if added in future) is backed up regularly

---

## Performance Tuning

### JVM Tuning
```bash
JAVA_OPTS="-Xms512m -Xmx1024m -XX:+UseG1GC -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions"
```

### Connection Pools
Configure in WebClientConfig for optimal performance based on load.

### Timeouts
Adjust NLP service timeout based on expected response times.

---

## Maintenance

### Dependency Updates
```bash
mvn versions:display-dependency-updates
mvn versions:display-plugin-updates
```

### Security Scanning
```bash
mvn dependency-check:check
```

### Regular Deployments
Implement CI/CD pipeline for automated testing and deployment.
