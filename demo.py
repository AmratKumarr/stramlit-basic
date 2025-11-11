import pandas as pd
import streamlit as st

# Set page configuration
st.set_page_config(page_title="Student Form", layout="centered")

st.title("🎓 Student Form")
st.write("Enter your name and marks below:")

# Create a form
with st.form("marks_form"):
    name = st.text_input("Student Name", value="")
    python = st.number_input("Enter Python Marks (out of 100)", min_value=0, max_value=100, value=0)
    maths = st.number_input("Enter Maths Marks (out of 100)", min_value=0, max_value=100, value=0)
    
    # ✅ Correct submit button
    submit = st.form_submit_button("Submit")

# Define helper functions
def std_percentage(marks):
    return round((marks / 200) * 100, 2)

def std_grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 80:
        return "A"
    elif pct >= 70:
        return "B+"
    elif pct >= 60:
        return "B"
    elif pct >= 50:
        return "C"
    else:
        return "F"

# Handle form submission
if submit:
    total_marks = python + maths
    percentage = std_percentage(total_marks)
    grade = std_grade(percentage)
    
    data = {
        "Student Name": [name],
        "Python Marks": [python],
        "Maths Marks": [maths],
        "Total Marks": [total_marks],
        "Percentage": [percentage],
        "Grade": [grade]
    }
    
    df = pd.DataFrame(data)
    st.success("✅ Form Submitted Successfully!")
    st.dataframe(df)
 