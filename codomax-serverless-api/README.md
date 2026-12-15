# AWS Lambda & Amazon API Gateway Serverless API

Serverless RESTful JSON API and interactive web dashboard built for the **AWS Lambda & Serverless** module during my AWS Cloud & DevOps internship at **Codomax**.

## Architecture Overview
- **Compute:** AWS Lambda (`codomax-serverless-api`, Python 3.13, `eu-west-1`)
- **API Layer:** Amazon API Gateway HTTP API (`codomax-http-api`, ID `e4p5dya2k4`)
- **IAM & Logging:** Custom execution role (`codomax-serverless-api-role`) with CloudWatch Logs permissions
- **Frontend:** Static HTML/CSS/JS dashboard (`index.html`) calling the live API Gateway Invoke URL

## Live Endpoints
Base Invoke URL: `https://e4p5dya2k4.execute-api.eu-west-1.amazonaws.com`

| Method | Path | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Returns API service metadata and available endpoints |
| `GET` | `/hello?name=Codomax` | Returns a personalized greeting and UTC timestamp |
| `GET` | `/tasks` | Returns the list of internship tasks |
| `POST` | `/tasks` | Validates and accepts a new JSON task (`{"title": "...", "status": "..."}`) |

## Project Structure
```text
codomax-serverless-api/
├── index.html                 # Interactive web dashboard (GitHub Pages ready)
├── lambda/
│   └── lambda_function.py     # Python 3.13 AWS Lambda handler
└── README.md                  # Project documentation
```
