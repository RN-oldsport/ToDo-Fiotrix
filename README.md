
# Todo Fiotrix API

A FastAPI-based task management API with PostgreSQL database.

- - - 
##  Installation & Setup

### Prerequisites
- Python 3.12+
- PostgreSQL 16+
- Git

### 1. Install PostgreSQL

**Ubuntu/Debian:**
```bash

sudo apt update
sudo apt install -y postgresql postgresql-contrib 
sudo systemctl start postgresql
sudo systemctl enable postgresql
```
**Note**: In case your dealing with **"intranet"**, use Mobinnet's mirror for PostgreSQL :) 

### 2. Create Database
```bash

sudo -u postgres psql
```
Run these SQL commands:
```sql
CREATE USER your_username WITH PASSWORD 'your_password';
CREATE DATABASE tasks OWNER your_username;
GRANT ALL PRIVILEGES ON DATABASE tasks TO your_username;
\q
```
### 3. Clone Project
```bash

git clone https://gitlab.chabokan.net/RastinNasiri/todo-fiotrix/
cd todo-fiotrix
```
### 4. Configure Database
Open **conf.py** and update the database URL:
```python
DATABASE_URL = "postgresql://your_username:your_password@localhost:5432/tasks"
```
### 5. Setup Python Environment
```bash

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On Linux/Mac
# venv\Scripts\activate   # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 6. Run the Application

```bash

fastapi dev app/main.py
```
Production mode (with Gunicorn + Uvicorn):

```bash

gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:8000
```
- - -
#  API Endpoints

Base URL: http://localhost:8000

## GET /tasks

Get all tasks.

- Request: No parameters

Response (200 OK):

```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "description": "Study documentation and build project",
    "is_completed": false,
    "created_at": "2026-05-07T10:00:00"
  },
  {
    "id": 2,
    "title": "Write README",
    "description": "Complete documentation for deployment",
    "is_completed": true,
    "created_at": "2026-05-07T11:00:00"
  }
]
```
- - -
## GET /tasks/{task_id}

Get a specific task by ID.

Path Parameters:
- `task_id:` integer, greater than 0
Response (200 OK):
```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Study documentation and build project",
  "is_completed": false,
  "created_at": "2026-05-07T10:00:00"
}
```
Response (404 Not Found):
```json
{
  "detail": "Task not found!"
}
```

- - -
## POST /tasks

Create a new task.

Request Example:
```json
{
  "title": "Complete project",
  "description": "Finish deployment and documentation",
  "is_completed": false
}
```

Notes:

- title is required (minimum 3 characters)

- description is optional

- is_completed is optional (default: false)

Response: 201 Created (No body)

Response (422 Unprocessable Entity):
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "ensure this value has at least 3 characters",
      "type": "value_error.any_str.min_length"
    }
  ]
}
```

- - -

## PUT /tasks/{task_id}
Update an existing task.

- Path parameter: task_id (integer, > 0)

- Request body (all fields optional):
```json
{
  "title": "Updated title",
  "description": "New description",
  "is_completed": true
}
```
Response: 204 No Content (No body)

Response (404 Not Found):
```json
{
  "detail": "Task not found!"
}
```

- - -
## DELETE /tasks/{task_id}
Delete a task.

- Path parameter: task_id (integer, > 0)

- Response: 204 No Content (No body)

- Response (404 Not Found):
```json
{
  "detail": "Task not found!"
}
```

- - -
# Deployment Instructions (Linux with Systemd)

## 1. Complete Installation Steps (1-5 from above)

### Create Systemd Service
Create service file:

```bash
  sudo nano /etc/systemd/system/fastapi.service
```
## 2.Paste this content:

```bash

[Unit]
Description=Todo Fiotrix API
After=network.target postgresql.service

[Service]
Type=forking
User=YOUR_USERNAME
WorkingDirectory=/home/YOUR_USERNAME/Documents/todo-fiotrix
Environment="PATH=/home/YOUR_USERNAME/Documents/todo-fiotrix/venv/bin"
Environment="DATABASE_URL=postgresql://YOUR_DB_USER:YOUR_DB_PASSWORD@localhost:5432/YOUR_DB_NAME"
ExecStart=/home/YOUR_USERNAME/Documents/todo-fiotrix/venv/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:8000 --pid /tmp/gunicorn.pid
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

## 3. Enable and Start Service

```bash

sudo systemctl daemon-reload
sudo systemctl enable fastapi
sudo systemctl start fastapi
sudo systemctl status fastapi
```

## 4. Service Management
```bash

sudo systemctl stop fastapi      # Stop service
sudo systemctl start fastapi     # Start service
sudo systemctl restart fastapi   # Restart after code changes
sudo journalctl -u fastapi -f    # View live logs
```

