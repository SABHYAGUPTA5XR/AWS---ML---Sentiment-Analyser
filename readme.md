# Cloud AI Sentiment Analyzer on AWS

This repository contains a Machine Learning web application deployed on Amazon Web Services (AWS). The application utilizes `TextBlob` for Natural Language Processing (NLP) to perform sentiment analysis and is built with a `Streamlit` front-end. 

The application is containerized using Docker and hosted on an AWS EC2 instance, pulling the image directly from Amazon Elastic Container Registry (ECR).

## Architecture
1. **Application:** Python, Streamlit, TextBlob
2. **Containerization:** Docker
3. **Container Registry:** Amazon ECR
4. **Cloud Compute:** Amazon EC2 (Ubuntu)

## Prerequisites
* Docker Desktop installed and running.
* AWS CLI installed and configured with IAM credentials.
* An active AWS Account.

---

## Phase 1: Local Setup & Dockerization

**1. Build the Docker Image:**

Bash

    docker build -t ai-application-on-aws .

**2\. Test Locally:**

Bash

    docker run -p 8501:8501 ai-application-on-aws

_Access the app at `http://localhost:8501`_

* * *

## Phase 2: AWS ECR (Container Registry)

**1\. Authenticate Docker with AWS ECR:**

Bash

    aws ecr get-login-password --region <YOUR_REGION> | docker login --username AWS --password-stdin <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>.amazonaws.com

**2\. Tag the Image:**

Bash

    docker tag ai-application-on-aws:latest <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>[.amazonaws.com/ai-application-on-aws:latest](https://.amazonaws.com/ai-application-on-aws:latest)

**3\. Push to AWS ECR:**

Bash

    docker push <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>[.amazonaws.com/ai-application-on-aws:latest](https://.amazonaws.com/ai-application-on-aws:latest)

* * *

## Phase 3: Initial EC2 Deployment

**1\. SSH into the EC2 Instance and Install Dependencies:**

Bash

    sudo apt-get update
    sudo apt-get install docker.io -y
    sudo systemctl start docker
    sudo chmod 666 /var/run/docker.sock

**2\. Configure AWS CLI on the Server:**

Bash

    aws configure

**3\. Pull and Run the Docker Image:**

Bash

    docker pull <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>[.amazonaws.com/ai-application-on-aws:latest](https://.amazonaws.com/ai-application-on-aws:latest)
    docker run -d -p 8501:8501 <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>[.amazonaws.com/ai-application-on-aws:latest](https://.amazonaws.com/ai-application-on-aws:latest)

_Access the app at `http://<EC2_PUBLIC_IP>:8501`_

* * *

## Phase 4: Server Restart & Session Management

_(Use these commands if the EC2 instance has been stopped and restarted)._

When an EC2 instance reboots, the Docker daemon socket permissions are reset, and the public IP address changes. To relaunch the application:

**1\. Re-apply Docker Permissions:**

Bash

    sudo systemctl start docker
    sudo chmod 666 /var/run/docker.sock

**2\. Clear Old Container Sessions:**

Bash

    docker rm -f $(docker ps -aq)

**3\. Relaunch the Application:**

Bash

    docker run -d -p 8501:8501 <YOUR_AWS_ACCOUNT_ID>.dkr.ecr.<YOUR_REGION>[.amazonaws.com/ai-application-on-aws:latest](https://.amazonaws.com/ai-application-on-aws:latest)

_Note: Update your browser with the newly assigned Public IPv4 address from the EC2 Dashboard._