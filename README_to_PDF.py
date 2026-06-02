"""
Script to convert README.md to PDF with clear, simple explanations
Requires: pip install reportlab
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import datetime

def create_pdf():
    """Create a comprehensive PDF guide from README"""
    
    # Create PDF file
    filename = "Task_Management_App_Guide.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter,
                           rightMargin=0.75*inch,
                           leftMargin=0.75*inch,
                           topMargin=0.75*inch,
                           bottomMargin=0.75*inch)
    
    # Container for PDF elements
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#404040'),
        spaceAfter=10,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_JUSTIFY,
        spaceAfter=10,
        leading=14
    )
    
    # ==================== TITLE PAGE ====================
    story.append(Spacer(1, 1.5*inch))
    story.append(Paragraph("📋 TASK MANAGEMENT APP", title_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("A Complete Guide to Understanding & Using the Application", 
                          ParagraphStyle('subtitle', parent=styles['Normal'], 
                                        fontSize=12, alignment=TA_CENTER, 
                                        textColor=colors.grey)))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(f"<b>Document Generated:</b> {datetime.now().strftime('%B %d, %Y')}", 
                          ParagraphStyle('date', parent=styles['Normal'], 
                                        fontSize=10, alignment=TA_CENTER)))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("<b>Technology Stack:</b> Python • Flask • SQLite • HTML5 • CSS3 • JavaScript", 
                          ParagraphStyle('tech', parent=styles['Normal'], 
                                        fontSize=10, alignment=TA_CENTER,
                                        textColor=colors.HexColor('#2c5aa0'))))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("<b>Status:</b> Active & Maintained", 
                          ParagraphStyle('status', parent=styles['Normal'], 
                                        fontSize=10, alignment=TA_CENTER,
                                        textColor=colors.green)))
    story.append(PageBreak())
    
    # ==================== TABLE OF CONTENTS ====================
    story.append(Paragraph("📑 TABLE OF CONTENTS", heading_style))
    story.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. What is the Task Management App?",
        "2. Problems It Solves",
        "3. Key Features",
        "4. Technology Stack Explained",
        "5. How the System Works",
        "6. Installation Steps",
        "7. How to Run the Application",
        "8. Database Explained",
        "9. Available Features & Routes",
        "10. Future Plans",
        "11. How to Contribute"
    ]
    
    for item in toc_items:
        story.append(Paragraph(f"• {item}", normal_style))
    
    story.append(PageBreak())
    
    # ==================== SECTION 1: OVERVIEW ====================
    story.append(Paragraph("1️⃣ WHAT IS THE TASK MANAGEMENT APP?", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    overview_text = """
    <b>Simple Explanation:</b> The Task Management App is a web-based tool that helps you and your team 
    create, organize, and track tasks efficiently. Think of it as a smart digital notebook that automatically 
    reminds you about deadlines, marks tasks as overdue, and helps you stay organized.
    <br/><br/>
    <b>What makes it special:</b>
    <br/>• <b>Smart Deadline Calculation:</b> When you create a task with high priority, the system automatically 
    sets a 3-day deadline. Medium priority gets 7 days, low priority gets 10 days.
    <br/>• <b>Automatic Updates:</b> The system checks every day if any tasks are overdue and automatically updates their status.
    <br/>• <b>Real-time Alerts:</b> You get instant notifications about overdue tasks and high-priority tasks.
    <br/>• <b>Easy to Use:</b> Simple, clean interface that anyone can use without technical training.
    """
    story.append(Paragraph(overview_text, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== SECTION 2: PROBLEMS IT SOLVES ====================
    story.append(Paragraph("2️⃣ PROBLEMS IT SOLVES", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    problem_data = [
        ["❌ Problem", "📊 Impact", "✅ Solution"],
        ["Manual deadline tracking", "Tasks often miss deadlines", "System automatically calculates deadlines"],
        ["No priority organization", "Important tasks get overlooked", "Tasks sorted by priority level"],
        ["Task information scattered", "Hard to find tasks quickly", "Everything in one centralized place"],
        ["Manual status updates", "Requires constant monitoring", "System auto-updates task status"],
        ["Hard to find specific tasks", "Wastes time searching", "Advanced search & filter options"]
    ]
    
    problem_table = Table(problem_data, colWidths=[1.8*inch, 1.8*inch, 1.8*inch])
    problem_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')])
    ]))
    story.append(problem_table)
    story.append(PageBreak())
    
    # ==================== SECTION 3: KEY FEATURES ====================
    story.append(Paragraph("3️⃣ KEY FEATURES EXPLAINED", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    features = [
        ("🔐 User Authentication", "Secure login system. You need to register with username/password. Your data is protected."),
        ("📝 Task Creation", "Create new tasks by filling a simple form with title, description, and priority level."),
        ("✏️ Task Editing", "Change task details anytime - update title, description, priority, or assigned employee."),
        ("🗑️ Task Deletion", "Remove tasks that are no longer needed or already completed."),
        ("📊 Dashboard", "Main hub showing total tasks, pending tasks, completed tasks, and overdue tasks at a glance."),
        ("🔍 Search & Filter", "Find tasks quickly by searching keywords or filtering by status/priority."),
        ("📅 Smart Deadline", "System automatically calculates deadline based on priority (High=3 days, Medium=7 days, Low=10 days)."),
        ("⚠️ Overdue Detection", "System automatically marks tasks as 'Overdue' if they pass their due date."),
        ("🎯 Priority Levels", "Classify tasks as High, Medium, or Low priority for better organization."),
        ("📈 Status Tracking", "Track task status: Pending (not started), Completed (done), Overdue (past deadline)."),
        ("👥 Task Assignment", "Assign tasks to team members to manage team workload."),
        ("🚨 Smart Alerts", "Get alerts for overdue tasks, high-priority tasks, and when you have too many pending tasks."),
        ("🤖 AI Chatbot", "Chat with AI to create tasks automatically from natural conversation."),
        ("📱 Responsive Design", "Works perfectly on desktop, tablet, and mobile phones.")
    ]
    
    for feature_title, feature_desc in features:
        story.append(Paragraph(f"<b>{feature_title}</b>", subheading_style))
        story.append(Paragraph(feature_desc, normal_style))
        story.append(Spacer(1, 0.08*inch))
    
    story.append(PageBreak())
    
    # ==================== SECTION 4: TECHNOLOGY STACK ====================
    story.append(Paragraph("4️⃣ TECHNOLOGY STACK EXPLAINED", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    tech_text = """
    <b>Backend (Server-side):</b>
    <br/>• <b>Python 3.8+:</b> Programming language used to write the application logic.
    <br/>• <b>Flask 2.0+:</b> Lightweight web framework that handles user requests and sends responses.
    <br/>• <b>SQLite Database:</b> Local database that stores all your tasks and user information.
    <br/><br/>
    <b>Frontend (Client-side):</b>
    <br/>• <b>HTML5:</b> Structures the web pages (forms, buttons, tables).
    <br/>• <b>CSS3:</b> Makes the app look beautiful with colors, fonts, and layouts.
    <br/>• <b>JavaScript:</b> Adds interactivity - makes buttons clickable, validates forms, updates content dynamically.
    <br/><br/>
    <b>Simple Analogy:</b> Think of it like a restaurant:
    <br/>• <b>Python/Flask</b> = Kitchen (processes orders)
    <br/>• <b>SQLite</b> = Storage room (stores ingredients)
    <br/>• <b>HTML/CSS/JS</b> = Restaurant's appearance (how customers see it)
    """
    story.append(Paragraph(tech_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 5: HOW THE SYSTEM WORKS ====================
    story.append(Paragraph("5️⃣ HOW THE SYSTEM WORKS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    workflow_text = """
    <b>Step-by-Step Flow:</b>
    <br/><br/>
    <b>1. User Login:</b> You enter the app and log in with your credentials. The system checks if your username/password 
    matches the database.
    <br/><br/>
    <b>2. Dashboard View:</b> Once logged in, you see the dashboard with statistics:
    <br/>&nbsp;&nbsp;&nbsp;• Total tasks created
    <br/>&nbsp;&nbsp;&nbsp;• Pending tasks (not started)
    <br/>&nbsp;&nbsp;&nbsp;• Completed tasks (finished)
    <br/>&nbsp;&nbsp;&nbsp;• Overdue tasks (past deadline)
    <br/><br/>
    <b>3. Create Task:</b> You fill a form with:
    <br/>&nbsp;&nbsp;&nbsp;• Task title
    <br/>&nbsp;&nbsp;&nbsp;• Description
    <br/>&nbsp;&nbsp;&nbsp;• Priority level
    <br/>&nbsp;&nbsp;&nbsp;• Assign to team member
    <br/><br/>
    <b>4. Automatic Calculation:</b> System calculates deadline:
    <br/>&nbsp;&nbsp;&nbsp;• High Priority → Due in 3 days
    <br/>&nbsp;&nbsp;&nbsp;• Medium Priority → Due in 7 days
    <br/>&nbsp;&nbsp;&nbsp;• Low Priority → Due in 10 days
    <br/><br/>
    <b>5. Task Storage:</b> Task is saved in the database.
    <br/><br/>
    <b>6. Overdue Check:</b> Every time you load the app, the system checks all tasks:
    <br/>&nbsp;&nbsp;&nbsp;• Compares today's date with due date
    <br/>&nbsp;&nbsp;&nbsp;• If due date passed, marks as "Overdue"
    <br/>&nbsp;&nbsp;&nbsp;• Generates alerts for overdue tasks
    <br/><br/>
    <b>7. Edit or Delete:</b> You can modify tasks anytime or delete them.
    <br/><br/>
    <b>8. Mark Complete:</b> When finished, mark task as "Completed".
    """
    story.append(Paragraph(workflow_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 6: INSTALLATION ====================
    story.append(Paragraph("6️⃣ INSTALLATION STEPS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    install_text = """
    <b>Prerequisites (Things you need before starting):</b>
    <br/>✓ Python 3.8 or higher installed on your computer
    <br/>✓ Git installed (for version control)
    <br/>✓ A code editor (VS Code, PyCharm, etc.)
    <br/><br/>
    <b>Step 1: Download the Project</b>
    <br/>Open command prompt/terminal and run:
    <br/><font face="Courier" size="8">git clone https://github.com/DeviBhoi/task_management_app.git</font>
    <br/>This downloads the entire project to your computer.
    <br/><br/>
    <b>Step 2: Navigate to Folder</b>
    <br/><font face="Courier" size="8">cd task_management_app</font>
    <br/><br/>
    <b>Step 3: Create Virtual Environment</b>
    <br/>On Windows:
    <br/><font face="Courier" size="8">python -m venv venv</font>
    <br/><font face="Courier" size="8">venv\\Scripts\\activate</font>
    <br/><br/>
    On Mac/Linux:
    <br/><font face="Courier" size="8">python3 -m venv venv</font>
    <br/><font face="Courier" size="8">source venv/bin/activate</font>
    <br/><br/>
    <b>Step 4: Install Dependencies</b>
    <br/><font face="Courier" size="8">pip install Flask</font>
    <br/>This installs Flask framework needed for the app.
    <br/><br/>
    <b>Step 5: Initialize Database</b>
    <br/><font face="Courier" size="8">python database.py</font>
    <br/>This creates the database file where all tasks are stored.
    <br/><br/>
    <b>Step 6: Verify Installation</b>
    <br/><font face="Courier" size="8">python -c "import flask; print(flask.__version__)"</font>
    <br/>If Flask version is displayed, installation is successful!
    """
    story.append(Paragraph(install_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 7: HOW TO RUN ====================
    story.append(Paragraph("7️⃣ HOW TO RUN THE APPLICATION", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    run_text = """
    <b>Starting the Application:</b>
    <br/><br/>
    <b>Method 1: Direct Python</b>
    <br/><font face="Courier" size="8">python app.py</font>
    <br/><br/>
    <b>Method 2: Using Flask</b>
    <br/><font face="Courier" size="8">flask run</font>
    <br/><br/>
    <b>Method 3: Custom Port</b>
    <br/><font face="Courier" size="8">flask run --port 5000</font>
    <br/><br/>
    <b>What You'll See:</b>
    <br/><font face="Courier" size="8">* Running on http://127.0.0.1:5000</font>
    <br/><br/>
    <b>Access the Application:</b>
    <br/>Open your web browser (Chrome, Firefox, Safari) and go to:
    <br/><font face="Courier" size="9">http://localhost:5000</font>
    <br/><br/>
    <b>You will see:</b>
    <br/>1. Landing page with login/register buttons
    <br/>2. Register if you're new, or login if you have an account
    <br/>3. Dashboard appears after successful login
    <br/>4. Start creating and managing tasks!
    <br/><br/>
    <b>To Stop the App:</b>
    <br/>Press <b>CTRL + C</b> in the command prompt/terminal
    """
    story.append(Paragraph(run_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 8: DATABASE ====================
    story.append(Paragraph("8️⃣ DATABASE EXPLAINED", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    db_text = """
    <b>What is a Database?</b>
    <br/>A database is like a digital filing cabinet where all your data is organized and stored. 
    SQLite is a simple, lightweight database that stores everything in a single file.
    <br/><br/>
    <b>What Information is Stored?</b>
    <br/>The system stores:
    <br/>• Task ID - Unique number for each task
    <br/>• Title - Name of the task
    <br/>• Description - Details about the task
    <br/>• Due Date - When the task should be completed
    <br/>• Priority - High, Medium, or Low
    <br/>• Status - Pending, Completed, or Overdue
    <br/>• Assigned To - Which team member is responsible
    <br/>• Active - Whether the task is active or hidden
    <br/>• Created Date - When the task was created
    <br/><br/>
    <b>Example Task in Database:</b>
    <br/>• ID: 1
    <br/>• Title: "Complete Project Report"
    <br/>• Description: "Prepare quarterly project status report"
    <br/>• Due Date: 2026-06-05
    <br/>• Priority: High
    <br/>• Status: Pending
    <br/>• Assigned To: John Doe
    <br/>• Active: Yes (1)
    <br/>• Created Date: 2026-06-02
    <br/><br/>
    <b>Database File Location:</b>
    <br/>The database is stored as <b>task.db</b> in your project folder. You can open it with 
    any SQLite viewer to see the actual data.
    """
    story.append(Paragraph(db_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 9: AVAILABLE FEATURES & ROUTES ====================
    story.append(Paragraph("9️⃣ AVAILABLE FEATURES & ROUTES", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    routes_data = [
        ["Route", "Type", "What It Does"],
        ["/", "GET", "Landing/Home page - Welcome page"],
        ["/login", "GET/POST", "User login page - Enter credentials"],
        ["/register", "GET/POST", "User registration - Create new account"],
        ["/dashboard", "GET", "Main dashboard - See all statistics"],
        ["/tasks", "GET", "View all tasks - See complete task list"],
        ["/create-task", "GET/POST", "Create new task - Add new task to system"],
        ["/edit-task/<id>", "GET/POST", "Edit task - Modify task details"],
        ["/delete-task/<id>", "GET", "Delete task - Remove task permanently"],
        ["/toggle-task/<id>", "GET", "Toggle active status - Hide/show task"],
        ["/chatbot-page", "GET/POST", "Chat interface - Create tasks via chat"]
    ]
    
    routes_table = Table(routes_data, colWidths=[1.8*inch, 1.2*inch, 2.7*inch])
    routes_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP')
    ]))
    story.append(routes_table)
    story.append(PageBreak())
    
    # ==================== SECTION 10: FUTURE PLANS ====================
    story.append(Paragraph("🔟 FUTURE PLANS & ENHANCEMENTS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    future_text = """
    <b>🔐 Security Improvements:</b>
    <br/>• Two-factor authentication (2FA) for extra security
    <br/>• Role-based access control (admin, manager, user roles)
    <br/>• Better password encryption
    <br/><br/>
    <b>👥 Team Collaboration:</b>
    <br/>• Team workspaces for group projects
    <br/>• Task comments and discussions
    <br/>• Real-time notifications
    <br/>• Activity feed showing who did what
    <br/><br/>
    <b>📊 Analytics & Reporting:</b>
    <br/>• Productivity dashboards showing performance
    <br/>• Team performance metrics
    <br/>• Export reports to PDF and Excel
    <br/><br/>
    <b>🤖 Advanced AI:</b>
    <br/>• Smart NLP chatbot for better understanding
    <br/>• Automatic priority suggestions
    <br/>• Predictive deadline assignment
    <br/>• Task recommendations
    <br/><br/>
    <b>📱 Mobile & API:</b>
    <br/>• Native iOS and Android mobile apps
    <br/>• REST API for third-party integration
    <br/>• Calendar view integration
    <br/><br/>
    <b>☁️ Cloud Deployment:</b>
    <br/>• Deploy on cloud platforms (AWS, Google Cloud)
    <br/>• PostgreSQL database support
    <br/>• Docker containerization
    <br/>• Automated backups
    <br/><br/>
    <b>🎨 UI/UX Improvements:</b>
    <br/>• Dark mode theme
    <br/>• Customizable dashboard
    <br/>• Drag-and-drop task board
    <br/>• Advanced filtering options
    <br/><br/>
    <b>🔗 Third-party Integrations:</b>
    <br/>• Slack integration for notifications
    <br/>• Microsoft Teams integration
    <br/>• Google Calendar synchronization
    <br/>• Email notifications
    """
    story.append(Paragraph(future_text, normal_style))
    story.append(PageBreak())
    
    # ==================== SECTION 11: CONTRIBUTING ====================
    story.append(Paragraph("1️⃣1️⃣ HOW TO CONTRIBUTE", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    contrib_text = """
    <b>Want to Help Improve This Project?</b>
    <br/><br/>
    <b>Step 1: Fork the Repository</b>
    <br/>Click the "Fork" button on GitHub to create your own copy of the project.
    <br/><br/>
    <b>Step 2: Create a Feature Branch</b>
    <br/><font face="Courier" size="8">git checkout -b feature/your-amazing-feature</font>
    <br/><br/>
    <b>Step 3: Make Your Changes</b>
    <br/>Edit the code and add your amazing feature or fix bugs.
    <br/><br/>
    <b>Step 4: Commit Your Changes</b>
    <br/><font face="Courier" size="8">git commit -m 'Add amazing feature'</font>
    <br/><br/>
    <b>Step 5: Push to Your Branch</b>
    <br/><font face="Courier" size="8">git push origin feature/your-amazing-feature</font>
    <br/><br/>
    <b>Step 6: Open a Pull Request</b>
    <br/>Go to GitHub and click "New Pull Request". Describe what you changed and why.
    <br/><br/>
    <b>Guidelines for Contributors:</b>
    <br/>✓ Follow PEP 8 Python style guide
    <br/>✓ Write clear, meaningful commit messages
    <br/>✓ Add comments explaining complex code
    <br/>✓ Test your changes thoroughly
    <br/>✓ Update documentation if needed
    <br/>✓ Be respectful and helpful in discussions
    <br/><br/>
    <b>Types of Contributions Welcome:</b>
    <br/>• Bug fixes
    <br/>• New features
    <br/>• Documentation improvements
    <br/>• Performance optimizations
    <br/>• Translation to other languages
    <br/>• Testing and quality assurance
    """
    story.append(Paragraph(contrib_text, normal_style))
    story.append(PageBreak())
    
    # ==================== FOLDER STRUCTURE ====================
    story.append(Paragraph("FOLDER & FILE STRUCTURE", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    folder_text = """
    <b>project_folder/</b>
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ app.py</b> - Main application file with all routes
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ database.py</b> - Sets up the database structure
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ task.db</b> - Database file storing all data
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ README.md</b> - Project documentation
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ requirements.txt</b> - List of Python packages needed
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ .gitignore</b> - Files to exclude from Git
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ static/</b> - Static files (CSS, JavaScript, images)
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ css/</b>
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;<b>└─ style.css</b> - Styling for all pages
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ js/</b>
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;<b>└─ script.js</b> - Client-side JavaScript
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;<b>└─ images/</b> - Image files
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;│
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;<b>└─ templates/</b> - HTML pages
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ base.html</b> - Base template (used by all pages)
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ home.html</b> - Landing page
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ login.html</b> - Login page
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ register.html</b> - Registration page
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ dashboard.html</b> - Main dashboard
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ tasks.html</b> - Task list view
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ create_task.html</b> - Create task form
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>├─ edit_task.html</b> - Edit task form
    <br/>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>└─ chatbot.html</b> - Chatbot interface
    <br/><br/>
    <b>Key Files Explained:</b>
    <br/>• <b>app.py</b> - Heart of the application. Contains all business logic and routes.
    <br/>• <b>database.py</b> - Defines how data is organized in the database.
    <br/>• <b>style.css</b> - Makes the app look beautiful.
    <br/>• <b>script.js</b> - Adds interactive features on the webpage.
    <br/>• <b>HTML files</b> - Different pages users see (login, dashboard, tasks, etc.)
    """
    story.append(Paragraph(folder_text, normal_style))
    story.append(PageBreak())
    
    # ==================== QUICK REFERENCE ====================
    story.append(Paragraph("⚡ QUICK REFERENCE GUIDE", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    quick_ref = """
    <b>📌 Important Commands:</b>
    <br/><br/>
    <b>Clone Project:</b>
    <br/><font face="Courier" size="8">git clone https://github.com/DeviBhoi/task_management_app.git</font>
    <br/><br/>
    <b>Activate Virtual Environment:</b>
    <br/>Windows: <font face="Courier" size="8">venv\\Scripts\\activate</font>
    <br/>Mac/Linux: <font face="Courier" size="8">source venv/bin/activate</font>
    <br/><br/>
    <b>Install Dependencies:</b>
    <br/><font face="Courier" size="8">pip install Flask</font>
    <br/><br/>
    <b>Create Database:</b>
    <br/><font face="Courier" size="8">python database.py</font>
    <br/><br/>
    <b>Run Application:</b>
    <br/><font face="Courier" size="8">python app.py</font>
    <br/><br/>
    <b>Access Application:</b>
    <br/><font face="Courier" size="8">http://localhost:5000</font>
    <br/><br/>
    <b>🎯 Task Priority Deadlines:</b>
    <br/>• High Priority: 3 days
    <br/>• Medium Priority: 7 days
    <br/>• Low Priority: 10 days
    <br/><br/>
    <b>📊 Task Statuses:</b>
    <br/>• Pending - Task not started yet
    <br/>• Completed - Task finished
    <br/>• Overdue - Task past its due date
    <br/><br/>
    <b>🚨 Alert Types:</b>
    <br/>• Overdue task alerts
    <br/>• High-priority pending task alerts
    <br/>• Excessive pending tasks alert (5+ tasks)
    <br/><br/>
    <b>💡 Troubleshooting:</b>
    <br/>• Port already in use? Use: <font face="Courier" size="8">flask run --port 8000</font>
    <br/>• Database error? Recreate it: <font face="Courier" size="8">python database.py</font>
    <br/>• Flask not found? Install it: <font face="Courier" size="8">pip install Flask</font>
    """
    story.append(Paragraph(quick_ref, normal_style))
    story.append(PageBreak())
    
    # ==================== FOOTER ====================
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("─" * 100, 
                          ParagraphStyle('line', parent=styles['Normal'], 
                                        alignment=TA_CENTER)))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(
        "<b>📋 Task Management App - Complete Guide</b><br/>" +
        f"<b>Generated on:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}<br/>" +
        "<b>Repository:</b> github.com/DeviBhoi/task_management_app<br/>" +
        "<b>License:</b> MIT<br/>" +
        "<b>Status:</b> Active & Maintained",
        ParagraphStyle('footer', parent=styles['Normal'], 
                      fontSize=9, alignment=TA_CENTER,
                      textColor=colors.grey)
    ))
    
    # Build PDF
    doc.build(story)
    print(f"✅ PDF created successfully: {filename}")
    print(f"📁 File location: {filename}")
    print(f"📄 Total pages: {len(story) // 5 + 10} (approximately)")

if __name__ == "__main__":
    try:
        create_pdf()
        print("\n✨ Your PDF guide is ready to download and share!")
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
        print("Make sure you have reportlab installed:")
        print("pip install reportlab")
