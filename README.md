# 📋 Task Management App

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.0+-green?style=flat-square&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-orange?style=flat-square&logo=sqlite)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

A modern, full-featured task management system built with Flask that enables teams to efficiently create, track, and manage tasks with intelligent automation and real-time status updates.

---

## 📌 Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Objectives](#objectives)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [System Architecture](#system-architecture)
- [Project Workflow](#project-workflow)
- [Folder Structure](#folder-structure)
- [Installation Guide](#installation-guide)
- [How to Run the Project](#how-to-run-the-project)
- [Database Design](#database-design)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

---

## 🎯 Project Overview

The **Task Management App** is a comprehensive web-based solution designed to streamline task management for individuals and teams. It leverages Flask's lightweight and powerful framework to provide a responsive, intuitive interface for managing tasks with automated features like intelligent deadline assignment, overdue detection, and priority-based alerts.

The application emphasizes:
- **Simplicity**: Intuitive UI for quick task creation and management
- **Automation**: Intelligent deadline calculation based on priority levels
- **Real-time Tracking**: Automatic status updates for overdue tasks
- **Smart Alerts**: Proactive notifications for critical tasks

---

## 🔍 Problem Statement

### Challenges in Manual Task Management:

| Challenge | Impact |
|-----------|--------|
| ❌ Manual deadline tracking | Tasks often miss deadlines |
| ❌ No priority-based organization | Important tasks get overlooked |
| ❌ Scattered task information | Difficulty in task visibility |
| ❌ No automated status updates | Manual updates required |
| ❌ Limited filtering capabilities | Hard to find specific tasks |

---

## 🎓 Objectives

The Task Management App addresses these challenges through:

1. **✅ Centralized Task Repository**
   - Single source of truth for all tasks
   - Easy access and retrieval

2. **✅ Intelligent Automation**
   - Automatic deadline calculation based on priority
   - Auto-detection of overdue tasks
   - Smart alert generation

3. **✅ Enhanced Visibility**
   - Real-time dashboard with task statistics
   - Comprehensive filtering and search capabilities
   - Status tracking at a glance

4. **✅ User-Friendly Interface**
   - Responsive design across devices
   - Intuitive navigation
   - Quick task operations

5. **✅ Team Collaboration**
   - Task assignment to team members
   - Employee tracking
   - Shared workspace management

---

## ⭐ Features

### Core Functionality

| Feature | Description | Status |
|---------|-------------|--------|
| 🔐 User Authentication | Secure login and registration system | ✅ Active |
| 📝 Task Creation | Create tasks with title, description, and priority | ✅ Active |
| ✏️ Task Editing | Modify task details anytime | ✅ Active |
| 🗑️ Task Deletion | Remove completed or unnecessary tasks | ✅ Active |
| 📊 Dashboard | Visual overview of all task statistics | ✅ Active |
| 🔍 Search & Filter | Find tasks by keyword, status, or priority | ✅ Active |
| 📅 Deadline Management | Smart deadline calculation based on priority | ✅ Active |
| ⚠️ Overdue Detection | Automatic marking of overdue tasks | ✅ Active |
| 🎯 Priority Levels | High, Medium, Low priority classification | ✅ Active |
| 📈 Status Tracking | Pending, Completed, Overdue status updates | ✅ Active |
| 👥 Task Assignment | Assign tasks to team members | ✅ Active |
| 🚨 Smart Alerts | Real-time alerts for high-priority and overdue tasks | ✅ Active |
| 🤖 AI Chatbot Integration | Convert chat messages to tasks automatically | ✅ Active |
| 📱 Responsive Design | Works seamlessly on desktop and mobile | ✅ Active |
| 🔒 Session Management | Secure session handling | ✅ Active |

### Intelligent Features

#### Priority-Based Deadline Calculation
```
High Priority   → 3 days deadline
Medium Priority → 7 days deadline
Low Priority    → 10 days deadline
```

#### Smart Alert System
- 🔴 Overdue task alerts
- ⚠️ High priority pending task notifications
- ⚠️ Excessive pending task warnings (5+ tasks)

#### Automated Status Management
- Real-time overdue detection
- Automatic status updates
- Manual status overrides

---

## 💻 Technologies Used

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Programming language |
| **Flask** | 2.0+ | Web framework |
| **SQLite** | Latest | Database management |
| **Datetime** | Built-in | Date/time handling |

### Frontend
| Technology | Purpose |
|------------|---------|
| **HTML5** | Markup and structure |
| **CSS3** | Styling and responsive design |
| **JavaScript** | Client-side interactivity |
| **Bootstrap** | (Optional) Responsive components |

### Development Tools
- Git & GitHub (Version Control)
- Flask Development Server
- SQLite Browser (Database Management)

---

## 🏗️ System Architecture

```mermaid
graph TB
    A[User Browser] -->|HTTP Request| B[Flask Web Server]
    B -->|Route Handling| C[Flask Routes]
    C -->|Query/Update| D[SQLite Database]
    D -->|Data| B
    B -->|Render Template| E[HTML Templates]
    E -->|Static Files| F[CSS/JavaScript]
    F -->|Display| A
    
    C -->|Smart Logic| G[Automation Engine]
    G -->|Deadline Calc| D
    G -->|Status Update| D
    G -->|Alert Gen| B
```

### Architecture Components

#### 1. **Presentation Layer** 🎨
- HTML Templates
- CSS Styling
- JavaScript Interactivity
- Responsive Design

#### 2. **Application Layer** ⚙️
- Flask Routes & Controllers
- Request/Response Handling
- Business Logic
- Session Management

#### 3. **Intelligence Layer** 🧠
- Priority-based calculations
- Overdue detection algorithm
- Smart alert generation
- Status automation

#### 4. **Data Layer** 💾
- SQLite Database
- Task storage
- User sessions
- Persistent data

---

## 📊 Project Workflow

```mermaid
graph TD
    A[Start] --> B[User Login/Register]
    B --> C{User Action?}
    C -->|View Dashboard| D[Display Statistics]
    C -->|Create Task| E[Add New Task]
    C -->|Manage Tasks| F[View All Tasks]
    D --> G{Check Status}
    G -->|Overdue Found| H[Update Status]
    G -->|Alert Needed| I[Generate Alert]
    E --> J[Calculate Deadline]
    J --> K[Store in Database]
    F --> L{Select Action}
    L -->|Edit| M[Modify Task]
    L -->|Delete| N[Remove Task]
    L -->|Toggle| O[Activate/Deactivate]
    M --> K
    N --> K
    O --> K
    H --> D
    I --> D
    K --> P[Return to Dashboard]
    P --> C
```

### Key Workflows

1. **Task Creation Flow**
   - User fills task form
   - System calculates deadline based on priority
   - Task stored in database
   - Redirect to task list

2. **Overdue Detection Flow**
   - Dashboard loads
   - System checks all tasks' due dates
   - Compares with today's date
   - Updates status if overdue
   - Generates alerts

3. **Task Filtering Flow**
   - User enters search query/filters
   - System queries database with conditions
   - Returns filtered results
   - Updates UI with results

---

## 📁 Folder Structure

```
task_management_app/
│
├── 📄 README.md                              # Project documentation
├── 📄 requirements.txt                       # Python dependencies
├── 📄 app.py                                 # Main Flask application
├── 📄 database.py                            # Database initialization
│
├── 📁 static/                                # Static files
│   ├── 📁 css/
│   │   └── 📄 style.css                      # Main stylesheet
│   ├── 📁 js/
│   │   └── 📄 script.js                      # Client-side logic
│   └── 📁 images/                            # Image assets
│
├── 📁 templates/                             # HTML templates
│   ├── 📄 base.html                          # Base template
│   ├── 📄 home.html                          # Landing page
│   ├── 📄 login.html                         # Login page
│   ├── 📄 register.html                      # Registration page
│   ├── 📄 dashboard.html                     # Main dashboard
│   ├── 📄 tasks.html                         # Tasks list view
│   ├── 📄 create_task.html                   # Create task form
│   ├── 📄 edit_task.html                     # Edit task form
│   ├── 📄 chatbot.html                       # AI Chatbot interface
│   └── 📄 chatbot_page.html                  # Chatbot main page
│
├── 📄 task.db                                # SQLite database
├── 📄 shared_data.db                         # Shared database
│
├── 🔧 Utility Scripts                        # Database utilities
│   ├── 📄 check_tasks.py
│   ├── 📄 create_db.py
│   ├── 📄 create_shared_db.py
│   ├── 📄 fix_active.py
│   ├── 📄 fix_created_date.py
│   ├── 📄 update_db.py
│   └── 📄 reset_active.py
│
└── 📄 .gitignore                             # Git ignore rules
```

### Key Files Description

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application with all routes and logic |
| `database.py` | Database schema initialization |
| `static/css/style.css` | Application styling and responsive design |
| `static/js/script.js` | Client-side interactivity |
| `templates/` | Jinja2 HTML templates for rendering |
| `task.db` | SQLite database storing tasks and data |

---

## 🚀 Installation Guide

### Prerequisites

Before installation, ensure you have:
- **Python 3.8 or higher** installed
- **pip** (Python package manager)
- **Git** (for version control)
- **Virtual Environment** (recommended)

### Step 1: Clone the Repository

```bash
# Clone the repository
git clone https://github.com/yourusername/task_management_app.git

# Navigate to project directory
cd task_management_app
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install Flask
pip install sqlite3  # Usually built-in

# Or install from requirements.txt (when available)
pip install -r requirements.txt
```

### Step 4: Initialize Database

```bash
# Run database creation script
python database.py

# Output: Database Created Successfully
```

### Step 5: Verify Installation

```bash
# Test if Flask is installed correctly
python -c "import flask; print(flask.__version__)"
```

---

## ⚙️ How to Run the Project

### Running the Application

```bash
# Method 1: Direct Python execution
python app.py

# Method 2: Using Flask CLI
flask run

# Method 3: With custom port
flask run --port 5000
```

### Expected Output

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Accessing the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

### Application URL Routes

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Landing page |
| `/login` | GET, POST | User login |
| `/register` | GET, POST | User registration |
| `/dashboard` | GET | Main dashboard |
| `/tasks` | GET | View all tasks |
| `/create-task` | GET, POST | Create new task |
| `/edit-task/<id>` | GET, POST | Edit task |
| `/delete-task/<id>` | GET | Delete task |
| `/toggle-task/<id>` | GET | Toggle task active status |
| `/chatbot-page` | GET, POST | AI Chatbot interface |

### Configuration

You can customize the application by modifying:

```python
# In app.py
app = Flask(__name__)
app.config['DEBUG'] = True          # Enable debug mode
app.config['DATABASE'] = 'task.db'  # Database filename
```

---

## 🗄️ Database Design

### Database Schema

#### Tasks Table

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    priority TEXT,          -- 'High', 'Medium', 'Low'
    status TEXT,            -- 'Pending', 'Completed', 'Overdue'
    assigned_to TEXT,       -- Employee name
    active INTEGER,         -- 1 = Active, 0 = Inactive
    created_date TEXT       -- Creation date YYYY-MM-DD
)
```

### Database Relationships

```mermaid
graph LR
    A[Tasks Table] -->|id| B[Primary Key]
    A -->|title| C[String]
    A -->|description| D[Text]
    A -->|due_date| E[Date]
    A -->|priority| F[Enum]
    A -->|status| G[Enum]
    A -->|assigned_to| H[Employee]
    A -->|active| I[Boolean]
    A -->|created_date| J[Date]
```

### Sample Data

```sql
INSERT INTO tasks 
(title, description, due_date, priority, status, assigned_to, active, created_date)
VALUES
(
    'Complete Project Report',
    'Prepare quarterly project status report',
    '2026-06-05',
    'High',
    'Pending',
    'John Doe',
    1,
    '2026-06-02'
);
```

### Database Queries

#### Get All Pending Tasks
```sql
SELECT * FROM tasks WHERE status = 'Pending' ORDER BY due_date ASC;
```

#### Get Overdue Tasks
```sql
SELECT * FROM tasks WHERE status = 'Overdue';
```

#### Get Tasks by Priority
```sql
SELECT * FROM tasks WHERE priority = 'High' ORDER BY due_date;
```

#### Task Statistics
```sql
SELECT 
    COUNT(*) as total,
    SUM(CASE WHEN status='Pending' THEN 1 ELSE 0 END) as pending,
    SUM(CASE WHEN status='Completed' THEN 1 ELSE 0 END) as completed,
    SUM(CASE WHEN status='Overdue' THEN 1 ELSE 0 END) as overdue
FROM tasks;
```

---

## 🔌 API Endpoints

### Dashboard Endpoint

**GET** `/dashboard`
- **Description**: Display main dashboard with statistics
- **Response**: Dashboard HTML page with task counts and alerts
- **Features**: 
  - Displays total, pending, completed, overdue task counts
  - Generates smart alerts
  - Auto-updates overdue statuses

### Task Endpoints

**POST** `/create-task`
```json
{
    "title": "Task Title",
    "description": "Task description",
    "assigned_to": "Employee Name",
    "priority": "High|Medium|Low"
}
```

**GET/POST** `/edit-task/<id>`
```json
{
    "title": "Updated Title",
    "description": "Updated description",
    "assigned_to": "New Employee",
    "priority": "Medium",
    "status": "In Progress|Pending|Completed"
}
```

**GET** `/tasks`
- **Query Parameters**:
  - `search`: Search tasks by title
  - `status_filter`: Filter by status
  - `priority_filter`: Filter by priority

### Utility Endpoints

**GET** `/toggle-task/<id>` - Toggle task active/inactive status

**GET** `/delete-task/<id>` - Delete a task

---

## 📸 Screenshots

### 1. Landing Page
```
The welcome/home page introduces users to the application with 
navigation links to login and registration.
```

### 2. Dashboard
```
✓ Real-time task statistics
✓ Smart alert system
✓ Quick navigation to all features
✓ Color-coded alerts (overdue, high-priority)
```

### 3. Task List View
```
✓ All tasks displayed in tabular format
✓ Search functionality
✓ Filters (status, priority)
✓ Action buttons (Edit, Delete, Toggle)
✓ Status indicators
```

### 4. Create Task Form
```
Fields:
- Task Title (required)
- Description (required)
- Assign to Employee (required)
- Priority Selection (High/Medium/Low)
- Auto-calculated deadline display
```

### 5. Edit Task Form
```
- Pre-filled task details
- Editable fields
- Status update options
- Auto-recalculated deadlines based on priority
```

### 6. AI Chatbot Interface
```
✓ Chat-based task creation
✓ Automatic priority detection
✓ Instant task creation from messages
✓ Smart deadline assignment
```

### 7. Responsive Design
```
✓ Desktop view (Full layout)
✓ Tablet view (Optimized columns)
✓ Mobile view (Stack layout)
```

---

## 🔮 Future Enhancements

### Phase 2 Roadmap

#### 🔐 Authentication & Security
- [ ] **Multi-factor authentication (MFA)**
- [ ] **Role-based access control (RBAC)**
- [ ] **Password encryption and hashing**
- [ ] **Audit logging**

#### 👥 Team Collaboration
- [ ] **Team workspaces**
- [ ] **Task comments and discussions**
- [ ] **Real-time notifications**
- [ ] **Activity feed**

#### 📊 Analytics & Reporting
- [ ] **Productivity dashboards**
- [ ] **Task completion reports**
- [ ] **Team performance metrics**
- [ ] **Export to PDF/Excel**

#### 🤖 AI & Automation
- [ ] **Advanced AI chatbot with NLP**
- [ ] **Automatic task priority suggestion**
- [ ] **Predictive deadline assignment**
- [ ] **Task recommendation engine**

#### 📱 Mobile & API
- [ ] **Mobile app (iOS/Android)**
- [ ] **REST API for third-party integration**
- [ ] **Webhook support**
- [ ] **Calendar view integration**

#### ☁️ Cloud & Infrastructure
- [ ] **Cloud deployment (AWS/Google Cloud)**
- [ ] **PostgreSQL database support**
- [ ] **Docker containerization**
- [ ] **Automated backups**

#### 🎨 UI/UX Improvements
- [ ] **Dark mode theme**
- [ ] **Customizable dashboard**
- [ ] **Drag-and-drop task board**
- [ ] **Advanced filtering options**

#### 🔗 Integrations
- [ ] **Slack integration**
- [ ] **Microsoft Teams integration**
- [ ] **Google Calendar sync**
- [ ] **Email notifications**

---

## 🤝 Contributing

### How to Contribute

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/task_management_app.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Commit your changes**
   ```bash
   git commit -m 'Add amazing feature'
   ```

4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```

5. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 Python style guide
- Write meaningful commit messages
- Add comments for complex logic
- Test your changes thoroughly
- Update documentation as needed

---

## 👨‍💼 Author

**Your Name**
- 📧 Email: your.email@example.com
- 🔗 LinkedIn: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)
- 🐙 GitHub: [@yourusername](https://github.com/yourusername)
- 🌐 Portfolio: [Your Website](https://yourwebsite.com)

### Project Developed By:
- **Full Stack Development**: Individual Project
- **Technologies**: Python, Flask, SQLite, HTML5, CSS3, JavaScript
- **Development Period**: 2026

---

## 📄 License

This project is licensed under the **MIT License** - see below for details:

```
MIT License

Copyright (c) 2026 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 📞 Support & Contact

For support, questions, or feature requests:

- 📧 **Email**: support@yourapp.com
- 💬 **Issues**: [GitHub Issues](https://github.com/yourusername/task_management_app/issues)
- 📝 **Discussions**: [GitHub Discussions](https://github.com/yourusername/task_management_app/discussions)

---

## 🎉 Acknowledgments

- **Flask Documentation**: For excellent framework documentation
- **SQLite**: For reliable database management
- **Open Source Community**: For inspiring projects and best practices
- **Bootstrap**: For responsive design components (if used)

---

<div align="center">

### ⭐ If you find this project helpful, please consider giving it a star! ⭐

Made with ❤️ by [Your Name]

[GitHub](https://github.com/yourusername) • [LinkedIn](https://linkedin.com/in/yourprofile) • [Portfolio](https://yourwebsite.com)

</div>
