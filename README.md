# 🖥️ Process Monitor - Django Backend System

A comprehensive process monitoring system with Django REST API backend and Python agent for real-time system monitoring.

## 📸 Screenshots

![Process Monitor Dashboard](screenshot.png)

## 🎯 Features

- **Real-time Process Monitoring**: Monitors 450+ system processes
- **Interactive Web Interface**: Tree-like expandable process hierarchy
- **RESTful API**: Django REST Framework with authentication
- **Statistics Dashboard**: CPU, Memory, and Process count metrics
- **Auto-refresh Capability**: Real-time updates every 5 seconds
- **Cross-platform Agent**: Works on macOS, Linux, and Windows
- **SQLite Database**: Persistent storage with proper schema

## 🏗️ Architecture

┌─────────────────┐ HTTP/REST API ┌──────────────────┐
│ Python Agent │ ◄─────────────────► │ Django Backend │
│ (Data Collector) │ (API + Database)│
└─────────────────┘ └──────────────────┘
│
▼
┌──────────────────┐
│ Web Frontend │
│ (HTML/JS/CSS) │
└──────────────────┘

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- pip
- Virtual environment

### 1. Clone Repository

git clone https://github.com/paras11420/process-monitor-system.git
cd process-monitor-system

### 2. Backend Setup

Create virtual environment
python3 -m venv venv
source venv/bin/activate

Install dependencies
pip install Django==4.2.0 djangorestframework==3.14.0 django-cors-headers==4.0.0 psutil==5.9.0

Run migrations
python manage.py migrate

Create API key
python manage.py shell

from monitor.models import APIKey
APIKey.objects.create(key='mac-agent-key-2025', name='Mac Agent')
exit()

Start server
python manage.py runserver

### 3. Agent Setup

In new terminal, navigate to agent directory
cd agent
source ../venv/bin/activate

Install agent dependencies
pip install psutil requests

Configure agent (edit config.ini if needed)
Run agent
python3 agent.py

### 4. Access Web Interface

Open your browser and navigate to: `http://127.0.0.1:8000`

## 📁 Project Structure

process-monitor-system/
├── README.md
├── requirements.txt
├── manage.py
├── db.sqlite3
├── process_monitor/ # Django project settings
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
├── monitor/ # Django app
│ ├── models.py # Database models
│ ├── views.py # API views
│ ├── serializers.py # DRF serializers
│ ├── urls.py # URL routing
│ └── templates/
│ └── monitor/
│ └── index.html # Frontend interface
└── agent/ # Process monitoring agent
├── agent.py # Main agent script
├── config.ini # Configuration file
└── requirements.txt # Agent dependencies

## 🔌 API Endpoints

### Authentication

All API calls require `X-API-Key` header with valid API key.

### Endpoints

#### POST /api/processes/

Send process data to backend

{
"hostname": "MacBook-Air.local",
"processes": [
{
"pid": 1234,
"ppid": 1,
"name": "chrome",
"cpu_percent": 15.2,
"memory_percent": 8.5,
"memory_info": 104857600,
"status": "running",
"create_time": 1692720000.0
}
]
}

#### GET /api/processes/latest/

Retrieve latest process data

- Query parameter: `hostname` (optional)

#### GET /api/hostnames/

Get list of all monitored hostnames

## 📊 Database Schema

### ProcessSnapshot

- `hostname`: Machine identifier
- `timestamp`: Data collection time
- `created_at`: Record creation time

### Process

- `pid`: Process ID
- `ppid`: Parent process ID
- `name`: Process name
- `cpu_percent`: CPU usage percentage
- `memory_percent`: Memory usage percentage
- `memory_info`: Memory usage in bytes
- `status`: Process status
- `create_time`: Process creation time

### APIKey

- `key`: Authentication key
- `name`: Key identifier
- `is_active`: Key status

## 🛠️ Configuration

### Agent Configuration (agent/config.ini)

[API]
base_url = http://localhost:8000
api_key = mac-agent-key-2025
endpoint = /api/processes/
timeout = 30

[AGENT]
interval = 60
max_retries = 3

## 📈 Performance

- **Monitoring Capacity**: 450+ processes
- **Memory Usage**: ~5GB tracking capability
- **Update Frequency**: 60-second intervals (configurable)
- **Response Time**: < 1 second API calls
- **Database**: SQLite for development, PostgreSQL recommended for production

## 🔧 Development

### Running Tests

### Creating Migrations

python manage.py makemigrations
python manage.py migrate

### Admin Interface

python manage.py createsuperuser

Access at http://127.0.0.1:8000/admin/

## 🚀 Production Deployment

1. **Environment Variables**: Use environment variables for sensitive data
2. **Database**: Switch to PostgreSQL for production
3. **Web Server**: Use nginx + gunicorn
4. **Security**: Implement proper CORS and security headers
5. **Monitoring**: Add application monitoring and logging

## 📋 Requirements

### Backend (Django)

- Django 4.2.0
- Django REST Framework 3.14.0
- django-cors-headers 4.0.0

### Agent

- psutil 5.9.0
- requests 2.31.0

## 🏆 Assignment Completion

This project fulfills all requirements:

- ✅ Process monitoring agent
- ✅ Django REST API backend
- ✅ Interactive web frontend
- ✅ Process hierarchy display
- ✅ Real-time data updates
- ✅ SQLite database storage
- ✅ API authentication
- ✅ Responsive UI design

## 👨‍💻 Developer

**Paras Goel**

- Built for Cyethack Solutions Django Developer Position
- Completed: August 22, 2025

## 📄 License

MIT License - see LICENSE file for details.
