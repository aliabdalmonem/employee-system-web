from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# ===============================
# Database
# ===============================

def get_db():
    conn = sqlite3.connect("employees.db")
    return conn


conn = get_db()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT,
    position TEXT,
    salary REAL,
    phone TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()


# ===============================
# Home
# ===============================

@app.route("/")
def home():
    return render_template("index.html")


# ===============================
# Add Employee
# ===============================

@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO employees
        VALUES(?,?,?,?,?,?,?,?)
        """, (
            request.form["id"],
            request.form["name"],
            request.form["age"],
            request.form["department"],
            request.form["position"],
            request.form["salary"],
            request.form["phone"],
            request.form["email"]
        ))

        conn.commit()
        conn.close()

        return redirect("/employees")

    return render_template("add.html")


# ===============================
# Show All Employees
# ===============================

@app.route("/employees")
def employees():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    data = cursor.fetchall()

    conn.close()

    return render_template(
        "employees.html",
        employees=data
    )


# ===============================
# Search Employee
# ===============================

@app.route("/search", methods=["GET", "POST"])
def search():

    employee = None

    if request.method == "POST":

        emp_id = request.form["id"]

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM employees WHERE id=?",
            (emp_id,)
        )

        employee = cursor.fetchone()

        conn.close()

    return render_template(
        "search.html",
        employee=employee
    )

# ===============================
# Update Employee
# ===============================

@app.route("/update", methods=["GET", "POST"])
def update():

    if request.method == "POST":

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE employees SET
        name=?,
        age=?,
        department=?,
        position=?,
        salary=?,
        phone=?,
        email=?
        WHERE id=?
        """, (
            request.form["name"],
            request.form["age"],
            request.form["department"],
            request.form["position"],
            request.form["salary"],
            request.form["phone"],
            request.form["email"],
            request.form["id"]
        ))

        conn.commit()
        conn.close()

        return redirect("/employees")


    return render_template("update.html")

# ===============================
# Delete Employee
# ===============================

@app.route("/delete/<int:id>")
def delete(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/employees")

# ===============================
# Run
# ===============================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=4000,
        debug=True
    )
