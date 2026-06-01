# 📄 Serverless Resume Portfolio Builder

A full-stack serverless web application built on AWS that allows users to upload and manage resume files through a clean, modern interface.

🌐 **Live Demo:** http://resume-portfolio-jade-2026.s3-website-us-east-1.amazonaws.com

---

## 🏗️ Architecture

User → S3 Static Website → API Gateway → Lambda → S3 File Storage

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS, JavaScript |
| Backend | AWS Lambda (Python) |
| API | AWS API Gateway (REST) |
| Storage | Amazon S3 |
| Deployment | AWS SAM / CloudFormation |
| Auth Setup | Amazon Cognito (in progress) |

---

## ✨ Features

- 📁 Upload resume files (PDF, DOC, DOCX)
- 📋 View all uploaded resumes
- ⚡ Serverless backend — no servers to manage
- 🌍 Hosted entirely on AWS
- 🚀 Automated deployment with AWS SAM

---

## 🚀 Deployment

```bash
# Install dependencies
sam build

# Deploy to AWS
sam deploy --guided
```

---

## 📚 What I Learned

- Designing and deploying serverless architectures on AWS
- Building REST APIs with API Gateway and Lambda
- Infrastructure as Code using AWS SAM and CloudFormation
- S3 static website hosting and bucket policies
- AWS IAM roles and permissions management

---

## 🔮 Upcoming Features

- 🔐 User authentication with Amazon Cognito
- 👀 In-browser PDF preview
- 🌐 Custom domain name
- 📧 Email notifications on upload
