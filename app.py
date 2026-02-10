from flask import Flask, render_template, request, redirect, session
import datetime

app = Flask(__name__)
app.secret_key = "college_helpdesk_secret"

# ================= CHATBOT LOGIC =================
def chatbot_response(user_input):
    text = user_input.lower()

    responses = {
        "admission": """
Admissions at Canara Engineering College are conducted through CET, COMEDK, and Management Quota.
Eligible candidates must have passed 2nd PUC / 10+2 with Physics, Chemistry, and Mathematics.
Relaxation is applicable for SC, ST, Cat-I, and OBC candidates as per government norms.
For guidance, contact the admissions office directly.
""",

        "cet": """
CET admissions are handled through the Karnataka Examination Authority (KEA).
Students must participate in counseling and select Canara Engineering College using CET Code E123.
Required documents include CET admission order, verification slip, SSLC & PUC marks cards.
""",

        "fees": """
The fee structure depends on the admission category (CET / COMEDK / Management).
Scholarships are available for eligible students based on income, caste, and merit.
Exact fee details can be obtained from the college office.
""",

        "courses": """
Undergraduate Programs Offered:
- Computer Science & Engineering (180 intake)
- Information Science & Engineering (120 intake)
- Artificial Intelligence & Machine Learning (120 intake)
- Computer Science & Design
- Computer Science & Business System
- Electronics & Communication Engineering
- Mechanical Engineering
""",

        "placements": """
Canara Engineering College has a strong Training & Placement Cell.
Nearly 90% placement in CSE & allied branches.
Median package around 7 LPA.
Highest packages range between 17 to 24 LPA.
Companies include Infosys, Amazon, Bosch, IBM, HP, and many more.
""",

        "hostel": """
Separate hostels for boys and girls are available.
Hostels provide hygienic food, Wi-Fi, security, and a disciplined environment.
Around 35% of students stay in campus hostels.
""",

        "uniform": """
College uniform is mandatory during academic hours.
Students are expected to follow discipline and dress code strictly.
""",

        "timings": """
College working hours are from 8:00 AM to 4:45 PM.
Laboratories, library, and placement training may extend beyond class hours when required.
""",

        "location": """
Canara Engineering College is located at:
Benjanapadavu, Bantwal Taluk,
Mangaluru, Karnataka – 574219.
Google Maps link is available on the website.
""",

        "contact": """
You can contact the college at:
Phone: +91 8792727001 / 8904737001
Email: enquiry@canaraengineering.in
"""
    }

    for keyword in responses:
        if keyword in text:
            return responses[keyword]

    return """
Thank you for contacting Canara Engineering College Helpdesk.
You may ask about admissions, CET, fees, courses, placements, hostels, timings, or facilities.
"""

# ================= ROUTES =================
@app.route("/", methods=["GET", "POST"])
def index():
    reply = ""
    user_msg = ""

    if request.method == "POST":
        user_msg = request.form.get("message")
        reply = chatbot_response(user_msg)

    return render_template(
        "index.html",
        response=reply,
        user_message=user_msg
    )

@app.route("/submit-query", methods=["POST"])
def submit_query():
    name = request.form["name"]
    email = request.form["email"]
    subject = request.form["subject"]
    message = request.form["message"]
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    with open("important_queries.txt", "a") as f:
        f.write(f"\n---\n{time}\n{name}\n{email}\n{subject}\n{message}\n")

    return redirect("/?submitted=true")

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin123":
            session["admin"] = True
            return redirect("/dashboard")
    return render_template("admin.html")

@app.route("/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect("/admin")

    try:
        with open("important_queries.txt") as f:
            data = f.read()
    except:
        data = "No queries yet."

    return render_template("dashboard.html", data=data)

@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/admin")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

