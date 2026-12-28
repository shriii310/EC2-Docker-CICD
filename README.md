# EC2 Docker CI/CD Pipeline

An end-to-end DevOps project that automates the testing, Docker image building, publishing, and deployment of a Flask application to AWS EC2 using GitHub Actions.

## Project Overview

This project demonstrates how to build a Continuous Integration and Continuous Deployment (CI/CD) pipeline using modern DevOps tools.

Whenever code is pushed to the main branch, GitHub Actions automatically runs unit tests, builds a Docker image, pushes it to Docker Hub, and deploys the updated application to an AWS EC2 instance using AWS Systems Manager (SSM).

## Architecture

```text
       Developer
           |
           | Git Push
           v
      GitHub Repository
           |
           v
      GitHub Actions
           |
           v
      Python Unit Tests
           |
           v
      Docker Image Build
           |
           v
        Docker Hub
           |
           v
     AWS OIDC Authentication
           |
           v
      AWS Systems Manager
           |
           v
         AWS EC2
           |
           v
      Docker Container
           |
           v
       Flask Application
        Port: 5000
```

## Technologies Used

- Python
- Flask
- Docker
- Docker Hub
- Git & GitHub
- GitHub Actions
- AWS EC2
- AWS Systems Manager (SSM)
- AWS IAM
- OpenID Connect (OIDC)
- Ubuntu Linux

## Key Features

- Flask-based REST API application.
- Automated Python unit testing using unittest.
- Docker-based application containerization.
- Automated Docker image building.
- Docker image publishing to Docker Hub.
- GitHub Actions CI/CD pipeline.
- Secure AWS authentication using GitHub OIDC.
- Automated EC2 deployment using AWS Systems Manager.
- Application health-check endpoint.
- Automatic container restart configuration.

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application status and timestamp |
| `/health` | Application health check |

Example health-check response:

```json
{
  "service": "EC2-Docker-CICD",
  "status": "healthy"
}
```

## Project Structure

```text
EC2-Docker-CICD/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   └── main.py
│
├── tests/
│   └── test_app.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
└── requirements.txt
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/shriii310/EC2-Docker-CICD.git
```

```bash
cd EC2-Docker-CICD
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run unit tests

```bash
python -m unittest discover -s tests -v
```

### 4. Run the Flask application

```bash
python app/main.py
```

Open:

```text
http://localhost:5000/
```

Health check:

```text
http://localhost:5000/health
```

## Run Using Docker

### 1. Build the Docker image

```bash
docker build -t ec2-docker-cicd .
```

### 2. Run the container

```bash
docker run -d --name ec2-cicd-app -p 5000:5000 ec2-docker-cicd
```

### 3. Verify the application

```bash
curl http://localhost:5000/health
```

## CI/CD Workflow

The automated pipeline consists of three main stages:

**1. Continuous Integration**
- Checks out the repository.
- Sets up Python.
- Installs dependencies.
- Executes unit tests.

**2. Docker Build and Publish**
- Builds the Docker image.
- Authenticates with Docker Hub using GitHub Secrets.
- Pushes the image to Docker Hub.

**3. Continuous Deployment**
- Authenticates with AWS using GitHub OIDC.
- Uses AWS Systems Manager to execute deployment commands.
- Pulls the latest Docker image on EC2.
- Updates and runs the application container.

## Security Implementation

- GitHub Secrets for sensitive credentials.
- AWS IAM role-based permissions.
- GitHub OIDC for temporary AWS credentials.
- AWS Systems Manager instead of exposing SSH credentials to GitHub Actions.
- EC2 Security Group restrictions for network access.

## Deployment Verification

The project was successfully deployed to an AWS EC2 Ubuntu instance.

Verified:
- GitHub Actions pipeline completed successfully.
- Docker image published to Docker Hub.
- AWS OIDC authentication successful.
- AWS SSM deployment command successful.
- EC2 Docker container running.
- Flask health endpoint returned HTTP 200 and healthy status.
- Application accessible through the public endpoint.

## Skills Demonstrated

- Linux server administration
- Docker containerization
- CI/CD pipeline implementation
- GitHub Actions automation
- AWS EC2 deployment
- IAM and OIDC authentication
- AWS Systems Manager
- Application monitoring and health checks
- Troubleshooting deployment and networking issues

## Author

**Shrived Gajanan Shivarkar**

Electronics and Telecommunication Engineering Student

GitHub: https://github.com/shriii310

Project Repository: https://github.com/shriii310/EC2-Docker-CICD