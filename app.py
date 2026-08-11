from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_NAME = "support.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            email TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            subject TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            resolution TEXT DEFAULT '',
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    status = request.args.get("status", "")
    search = request.args.get("search", "").strip()

    conn = get_db()
    query = "SELECT * FROM tickets WHERE 1=1"
    params = []

    if status:
        query += " AND status = ?"
        params.append(status)

    if search:
        query += """ AND (
            customer_name LIKE ? OR email LIKE ? OR
            subject LIKE ? OR category LIKE ?
        )"""
        term = f"%{search}%"
        params.extend([term, term, term, term])

    query += """
        ORDER BY
        CASE priority
            WHEN 'High' THEN 1
            WHEN 'Medium' THEN 2
            ELSE 3
        END,
        id DESC
    """

    tickets = conn.execute(query, params).fetchall()

    stats = {
        "total": conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0],
        "open": conn.execute("SELECT COUNT(*) FROM tickets WHERE status='Open'").fetchone()[0],
        "progress": conn.execute("SELECT COUNT(*) FROM tickets WHERE status='In Progress'").fetchone()[0],
        "resolved": conn.execute("SELECT COUNT(*) FROM tickets WHERE status='Resolved'").fetchone()[0],
    }

    conn.close()
    return render_template("index.html", tickets=tickets, stats=stats,
                           selected_status=status, search=search)

@app.route("/new", methods=["GET", "POST"])
def new_ticket():
    if request.method == "POST":
        data = {
            "customer_name": request.form["customer_name"].strip(),
            "email": request.form["email"].strip(),
            "category": request.form["category"],
            "priority": request.form["priority"],
            "subject": request.form["subject"].strip(),
            "description": request.form["description"].strip(),
        }

        if not all(data.values()):
            flash("Please complete all required fields.", "error")
            return render_template("new_ticket.html", form=data)

        conn = get_db()
        cursor = conn.execute("""
            INSERT INTO tickets
            (customer_name, email, category, priority, subject, description, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data["customer_name"], data["email"], data["category"],
            data["priority"], data["subject"], data["description"],
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ))
        ticket_id = cursor.lastrowid
        conn.commit()
        conn.close()

        flash(f"Ticket #{ticket_id} created successfully.", "success")
        return redirect(url_for("index"))

    return render_template("new_ticket.html", form={})

@app.route("/ticket/<int:ticket_id>", methods=["GET", "POST"])
def ticket_detail(ticket_id):
    conn = get_db()

    if request.method == "POST":
        status = request.form["status"]
        resolution = request.form["resolution"].strip()

        conn.execute("""
            UPDATE tickets
            SET status = ?, resolution = ?
            WHERE id = ?
        """, (status, resolution, ticket_id))
        conn.commit()
        flash(f"Ticket #{ticket_id} updated successfully.", "success")

    ticket = conn.execute(
        "SELECT * FROM tickets WHERE id = ?", (ticket_id,)
    ).fetchone()
    conn.close()

    if ticket is None:
        flash("Ticket not found.", "error")
        return redirect(url_for("index"))

    return render_template("ticket_detail.html", ticket=ticket)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
