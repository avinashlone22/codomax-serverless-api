import json
from datetime import datetime, timezone

TASKS = [
    {"id": 1, "title": "Configure Custom VPC & Private RDS", "status": "completed"},
    {"id": 2, "title": "Deploy AWS Lambda Function", "status": "completed"},
    {"id": 3, "title": "Connect Amazon API Gateway HTTP API", "status": "in-progress"},
]


def build_response(status_code, payload):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        },
        "body": json.dumps(payload),
    }


def lambda_handler(event, context):
    if not isinstance(event, dict):
        event = {}

    http_ctx = (event.get("requestContext") or {}).get("http") or {}
    method = http_ctx.get("method") or event.get("httpMethod") or "GET"
    path = event.get("rawPath") or event.get("path") or "/"
    query_params = event.get("queryStringParameters") or {}

    if method == "OPTIONS":
        return build_response(200, {"status": "ok"})

    if path == "/" and method == "GET":
        return build_response(
            200,
            {
                "service": "Codomax Serverless API",
                "status": "online",
                "endpoints": ["GET /", "GET /hello?name=Avinash", "GET /tasks", "POST /tasks"],
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
        )

    if path == "/hello" and method == "GET":
        name = query_params.get("name", "Intern")
        return build_response(
            200,
            {
                "status": "ok",
                "message": f"Hello, {name}, from AWS Lambda!",
                "path": path,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
        )

    if path == "/tasks" and method == "GET":
        return build_response(
            200,
            {
                "status": "ok",
                "count": len(TASKS),
                "tasks": TASKS,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
        )

    if path == "/tasks" and method == "POST":
        raw_body = event.get("body") or "{}"
        try:
            data = json.loads(raw_body) if isinstance(raw_body, str) else raw_body
        except json.JSONDecodeError:
            return build_response(400, {"status": "error", "message": "Invalid JSON body"})

        title = (data.get("title") or "").strip()
        if not title:
            return build_response(400, {"status": "error", "message": "Field 'title' is required"})

        new_task = {
            "id": len(TASKS) + 1,
            "title": title,
            "status": data.get("status", "pending"),
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }
        return build_response(
            201,
            {
                "status": "created",
                "message": "Task accepted by serverless API",
                "task": new_task,
            },
        )

    return build_response(404, {"status": "not_found", "method": method, "path": path})
