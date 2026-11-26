from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# Store student records
students = []


# Check Student Eligibility
def check_eligibility(student):

    if student["cgpa"] < 7:
        return "Not Eligible"

    elif student["attendance"] < 75:
        return "Not Eligible"

    elif student["income"] > 500000:
        return "Not Eligible"

    elif student["backlogs"] > 1:
        return "Not Eligible"

    elif student["enrollment"] != "Active":
        return "Not Eligible"

    elif student["cgpa"] >= 8.5 and student["attendance"] >= 85:
        return "Highly Eligible"

    else:
        return "Eligible"


# Show Eligible Students
@app.route("/eligible")
def eligible_students():

    eligible = []

    for s in students:
        if check_eligibility(s) == "Eligible":
            eligible.append(s)

    return render_template(
        "eligible.html",
        students=eligible
    )

# Screen Individual Student
@app.route("/screen", methods=["GET", "POST"])
def screen_student():

    if request.method == "POST":

        student_id = request.form["id"]

        for s in students:
            if s["id"] == student_id:

                status = check_eligibility(s)

                return render_template(
                    "result.html",
                    student=s,
                    status=status
                )

        return "Student Not Found"

    return render_template("individual.html")

# Screen All Students
@app.route("/screen-all")
def screen_all_students():

    results = []

    for s in students:
        status = check_eligibility(s)

        results.append({
            "student": s,
            "status": status
        })

    return render_template(
        "all_screening.html",
        results=results
    )
# Search Student
@app.route("/search", methods=["GET", "POST"])
def search_student():

    if request.method == "POST":

        student_id = request.form["id"]

        for s in students:
            if s["id"] == student_id:
                return render_template(
                    "result.html",
                    student=s,
                    status=check_eligibility(s)
                )

        return "Student Not Found"

    return render_template("search.html")
# Display Highly Eligible Students
@app.route("/highly-eligible")
def highly_eligible_students():

    highly_eligible = []

    for s in students:

        status = check_eligibility(s)

        if status == "Highly Eligible":
            highly_eligible.append(s)

    return render_template(
        "highly_eligible.html",
        students=highly_eligible
    )
# Rank Eligible Students
@app.route("/ranking")
def rank_students():

    eligible = []

    for s in students:

        status = check_eligibility(s)

        if status == "Eligible" or status == "Highly Eligible":
            eligible.append(s)

    eligible.sort(key=lambda x: x["cgpa"], reverse=True)

    return render_template(
        "ranking.html",
        students=eligible
    )
# Scholarship Summary
@app.route("/summary")
def scholarship_summary():

    total = len(students)
    eligible = 0
    highly_eligible = 0
    not_eligible = 0

    for s in students:

        status = check_eligibility(s)

        if status == "Eligible":
            eligible += 1

        elif status == "Highly Eligible":
            highly_eligible += 1

        else:
            not_eligible += 1

    return render_template(
        "summary.html",
        total=total,
        eligible=eligible,
        highly_eligible=highly_eligible,
        not_eligible=not_eligible
    )
# Screening Date and Time
@app.route("/screening-time")
def screening_time():

    current_time = datetime.now()

    return render_template(
        "screening.html",
        date=current_time.strftime("%d-%m-%Y"),
        time=current_time.strftime("%I:%M:%S %p")
    )
# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Add Student Form
@app.route("/add", methods=["GET"])
def add():
    return render_template("add.html")


# Save Student
@app.route("/add", methods=["POST"])
def save_student():

    student = {
        "id": request.form["id"],
        "name": request.form["name"],
        "programme": request.form["programme"],
        "semester": int(request.form["semester"]),
        "cgpa": float(request.form["cgpa"]),
        "attendance": float(request.form["attendance"]),
        "income": float(request.form["income"]),
        "backlogs": int(request.form["backlogs"]),
        "category": request.form["category"],
        "extracurricular": request.form["extracurricular"],
        "first_generation": request.form["first_generation"],
        "disability": request.form["disability"],
        "enrollment": request.form["enrollment"]
    }

    students.append(student)

    status = check_eligibility(student)

    return render_template(
        "result.html",
        student=student,
        status=status
    )


# View All Students
@app.route("/student", methods=["GET"])
def view_students():

    return render_template(
        "student.html",
        students=students
    )


# Run Application
if __name__ == "__main__":
    app.run(debug=True, port=5000)