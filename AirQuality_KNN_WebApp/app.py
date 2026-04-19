from flask import Flask, render_template, request, redirect, session, send_file
from model_knn import train_knn_model, predict_knn
import pandas as pd
from fpdf import FPDF

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# ------------------ TRAIN KNN MODEL ------------------
model, scaler, numeric_cols, accuracy, cm, cls_report, f1, precision, recall = train_knn_model()

# ------------------ LOAD DATA FOR DATA TABLE ------------------
full_df = pd.read_csv("Air_Quality (1).csv")
df_sample = full_df[numeric_cols].head(15)
sample_rows = df_sample.values.tolist()

# ------------------ LOGIN CREDENTIALS WITH ROLES ------------------
USERS = {
    "admin": {"password": "1234", "role": "admin"},
    "user": {"password": "1111", "role": "user"},
}

# ------------------ LOGIN PAGE ------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        if user in USERS and USERS[user]["password"] == pwd:
            session["user"] = user
            session["role"] = USERS[user]["role"]

            # Redirect Admin
            if session["role"] == "admin":
                return redirect("/admin")

            # Redirect Normal User
            return redirect("/home")

        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")

# ------------------ USER DASHBOARD ------------------
@app.route("/home")
def home():
    if "user" not in session:
        return redirect("/")

    return render_template(
        "index.html",
        cols=numeric_cols,
        accuracy=round(accuracy * 100, 2),
        cm=cm.tolist(),
        report=cls_report,
        f1=f1,
        precision=precision,
        recall=recall,
        sample_rows=sample_rows
    )

# ------------------ PREDICT PAGE ------------------
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect("/")

    values = [float(request.form[col]) for col in numeric_cols]
    result = predict_knn(model, scaler, numeric_cols, values)

    return render_template(
        "index.html",
        cols=numeric_cols,
        accuracy=round(accuracy * 100, 2),
        prediction=result,
        cm=cm.tolist(),
        report=cls_report,
        f1=f1,
        precision=precision,
        recall=recall,
        sample_rows=sample_rows
    )

# ------------------ ADMIN PANEL ------------------
@app.route("/admin")
def admin_panel():
    if "user" not in session:
        return redirect("/")

    if session["role"] != "admin":
        return "❌ Access Denied — Only Admins Can Access This Page"

    logs = ["Model Loaded Successfully", "Admin Logged In", "System Running"]
    users_list = list(USERS.keys())

    return render_template(
        "admin.html",
        username=session["user"],
        logs=logs,
        users=users_list
    )

# ------------------ PDF DOWNLOAD ------------------
@app.route("/download_report")
def download_report():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=16)

    pdf.cell(200, 10, "KNN Model Report", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, f"Accuracy: {round(accuracy * 100, 2)}%")
    pdf.multi_cell(0, 10, f"F1 Score: {f1}")
    pdf.multi_cell(0, 10, f"Precision: {precision}")
    pdf.multi_cell(0, 10, f"Recall: {recall}")
    pdf.multi_cell(0, 10, "Confusion Matrix:\n" + str(cm))

    filename = "KNN_Report.pdf"
    pdf.output(filename)

    return send_file(filename, as_attachment=True)

# ------------------ LOGOUT ------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)
