
import streamlit as st
import pandas as pd

# Page configuration
st.subheader("Student Grade Manager")

# Initialize student records
if "students" not in st.session_state:
    st.session_state.students = []

# Grade calculation function and mapping
def calculate_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    elif mark >= 50:
        return "E"
    else:
        return "Fail"


# Student input section
student_name = st.text_input("Student Name")

student_mark = st.number_input(
    "Student Mark",
    min_value=0,
    max_value=100,
    value=0,
    step=1
)

# Add student button
if st.button("Add Student"):

    if student_name.strip() == "":
        st.error("Please enter student name")

    else:
        grade = calculate_grade(student_mark)

        st.session_state.students.append({
            "Name": student_name.strip(),
            "Mark": student_mark,
            "Grade": grade
        })

        st.success("Student added successfully!")

# Display student records
st.subheader("Student results")

if st.session_state.students:

    df = pd.DataFrame(st.session_state.students)
    df_display = df.copy()
    df_display['Mark'] = df_display['Mark'].astype(str)
    st.dataframe(

        df_display,
        width='stretch',
        hide_index=True
    ) 

    # Calculate statistics
    average = df["Mark"].mean()
    highest = df["Mark"].max()
    lowest = df["Mark"].min()


    col1, col2, col3 = st.columns(3)

    col1.metric("Average Marks", f"{average:.2f}")
    col2.metric("Highest Marks", highest)
    col3.metric("Lowest Marks", lowest)

    # Grade summary
    st.subheader("Grade Summary")

    grade_counts = df["Grade"].value_counts()

    st.dataframe(
        grade_counts.rename_axis("Grade").reset_index(name="Student Count"),
        use_container_width=True,
        hide_index=True
    )

    # Clear records
    if st.button("Clear All Records"):
        st.session_state.students = []
        st.rerun()

else:
    st.info("No student records available. Please add students.")
