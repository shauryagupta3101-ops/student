import streamlit as st
import json
import os

# ---------------------- Setup ----------------------
FILE = "students.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump([], f)

# ---------------------- Data Functions ----------------------
def load_students():
    with open(FILE, "r") as f:
        return json.load(f)


def save_students(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def calculate_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    else:
        return "C"

# ---------------------- Page Config ----------------------
st.set_page_config(page_title="Student Dashboard", page_icon="🎓", layout="wide")

# ---------------------- Custom Styling ----------------------
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#0f172a,#1e293b);
}

h1,h2,h3,label {
    color:#e2e8f0;
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 18px;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.stButton>button {
    background: linear-gradient(90deg,#22c55e,#06b6d4);
    color:white;
    border-radius:12px;
    height:3em;
    font-weight:bold;
    border:none;
}

.stTextInput>div>div>input {
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------- Header ----------------------
st.title("🎓 Student Management Dashboard")
st.caption("✨ Manage Records • Track Performance • Simple & Smart")

menu = st.sidebar.radio("📚 Menu", [
    "➕ Add Student",
    "📋 View Students",
    "✏️ Update Marks",
    "🗑 Delete Student"
])

# ---------------------- Add Student ----------------------
if menu == "➕ Add Student":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("➕ Add New Student")

    col1, col2 = st.columns(2)

    with col1:
        roll = st.number_input("🎯 Roll Number", min_value=1)
        name = st.text_input("👤 Student Name")

    with col2:
        marks = st.number_input("📝 Marks", min_value=0, max_value=100)

    if st.button("✅ Add Student"):
        data = load_students()

        if any(s["roll"] == roll for s in data):
            st.error("❌ Roll Number Already Exists")
        else:
            data.append({"roll": roll, "name": name, "marks": marks})
            save_students(data)
            st.success("🎉 Student Added Successfully!")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- View Students ----------------------
elif menu == "📋 View Students":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📋 Student Records")

    data = load_students()

    if not data:
        st.warning("No Records Found")
    else:
        total = len(data)
        avg = sum(s["marks"] for s in data) / total

        col1, col2 = st.columns(2)
        col1.metric("👨‍🎓 Total Students", total)
        col2.metric("📊 Average Marks", f"{avg:.2f}")

        for s in data:
            grade = calculate_grade(s["marks"])
            st.info(f"🎯 Roll: {s['roll']} | 👤 {s['name']} | 📝 {s['marks']} | 🏆 Grade: {grade}")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Update Student ----------------------
elif menu == "✏️ Update Marks":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✏️ Update Student Marks")

    roll = st.number_input("Enter Roll Number", min_value=1)
    new_marks = st.number_input("Enter New Marks", min_value=0, max_value=100)

    if st.button("🔄 Update"):
        data = load_students()

        for s in data:
            if s["roll"] == roll:
                s["marks"] = new_marks
                save_students(data)
                st.success("✅ Marks Updated Successfully")
                break
        else:
            st.error("❌ Student Not Found")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Delete Student ----------------------
elif menu == "🗑 Delete Student":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🗑 Delete Student Record")

    roll = st.number_input("Enter Roll Number to Delete", min_value=1)

    if st.button("❌ Delete"):
        data = load_students()
        new_data = [s for s in data if s["roll"] != roll]

        if len(new_data) == len(data):
            st.error("Student Not Found")
        else:
            save_students(new_data)
            st.success("🗑 Student Deleted Successfully")

    st.markdown('</div>', unsafe_allow_html=True)
