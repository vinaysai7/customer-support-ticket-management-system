# Customer Support Ticket Management System

A web-based customer support ticket management system built with Python, Flask, SQLite, HTML, and CSS. It helps support teams create, prioritize, search, track, and resolve customer requests.

## Features
- Create customer support tickets
- Capture customer name and email
- Categorize support requests
- Assign Low, Medium, or High priority
- Track Open, In Progress, and Resolved statuses
- Add resolution notes
- Search by customer, email, subject, or category
- Filter tickets by status
- Dashboard with ticket counts
- Responsive web interface

## Tech Stack
- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure
```text
customer-support-ticket-management-system/
├── app.py
├── requirements.txt
├── README.md
├── seed_demo_data.py
├── .gitignore
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── new_ticket.html
│   └── ticket_detail.html
└── screenshots/
    ├── dashboard.png
    ├── resolved-tickets.png
    └── ticket-resolution.png
```

## Customer Support Workflow
```text
Customer Issue
      ↓
Create Ticket
      ↓
Categorize & Prioritize
      ↓
Open
      ↓
In Progress
      ↓
Investigate / Resolve
      ↓
Resolved
      ↓
Resolution Notes
```

## Installation

Clone the repository:
```bash
git clone https://github.com/vinaysai7/customer-support-ticket-management-system.git
cd customer-support-ticket-management-system
```

Create and activate a virtual environment on Windows:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:
```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run:
```bash
python app.py
```

Open `http://127.0.0.1:5000`

## Demo Data

`seed_demo_data.py` creates 10 realistic customer-support tickets with different categories, priorities, statuses, and resolution notes.

Run:
```bash
python seed_demo_data.py
python app.py
```

> The demo script resets the local `support.db` ticket data before inserting demo records. Do not run it if you need to preserve existing local tickets.

## Screenshots

### Support Dashboard
![Dashboard](screenshots/dashboard.png)

### Resolved Tickets
![Resolved Tickets](screenshots/resolved-tickets.png)

### Ticket Resolution Workflow
![Ticket Resolution](screenshots/ticket-resolution.png)

## Example Support Scenarios
- Duplicate payments
- Password reset issues
- Delayed orders
- Delivery problems
- Account information updates
- Refund delays
- Technical application issues
- Damaged packages
- Delivery address changes
- Customer feedback

## Key Learning Outcomes
- Built a CRUD-style support workflow using Flask and SQLite
- Implemented status and priority management
- Designed a customer-support dashboard
- Implemented search and filtering
- Practiced issue tracking and resolution workflows
- Designed a user-focused web interface

## Future Improvements
- Agent login and role-based access
- Email notifications
- Ticket assignment
- SLA and response-time tracking
- Customer satisfaction ratings
- FAQ/chatbot integration
- Reporting and analytics

## Author
**Vinay Babu**  
B.Tech – Computer Science and Engineering
