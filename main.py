import streamlit as st

# Configure the page
st.set_page_config(
    page_title="CGPA Calculator (4.0 Scale)",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="auto",
    menu_items={
        "Get Help": "https://github.com/Siddhesh-Agarwal/CGPA-Calculator/discussions",
        "Report a bug": "https://github.com/Siddhesh-Agarwal/CGPA-Calculator/issues/new",
        "About": "CGPA Calculator based on 4.0 scale",
    },
)

# New Grading System Dictionary
grade_to_point = {
    "A": 4.00,
    "A-": 3.75,
    "B+": 3.50,
    "B": 3.00,
    "B-": 2.75,
    "C+": 2.50,
    "C": 2.00,
    "C-": 1.75,
    "D+": 1.50,
    "D": 1.00,
    "F": 0.00,
}
grades = list(grade_to_point.keys())

def calculate_cgpa(
    grade_points: list[float],
    credits: list[float],
    previous_cgpa: float = 0,
    previous_credit: float = 0,
) -> float:
    """
    Calculates GPA or CGPA.
    """
    current_sem_credits = sum(credits)
    total_credits = current_sem_credits + previous_credit
    
    if total_credits == 0:
        return 0.00

    # Calculate points earned this semester
    current_sem_points = sum(
        gp * c for gp, c in zip(grade_points, credits)
    )
    
    # Calculate points carried over from previous semesters
    previous_points = previous_cgpa * previous_credit
    
    total_points = current_sem_points + previous_points
    
    return total_points / total_credits

# -- UI Layout --

st.title("CGPA Calculator")
st.markdown("Calculate your Semester GPA and Cumulative GPA based on the **4.00 scale**.")

# Display Formula
st.latex(r"GPA = \frac{\sum (Grade Point \times Credit)}{\sum Credit}")

# Updated Grade Table
with st.expander("View Grading Scale (Max 4.00)"):
    st.markdown("""
    | Grade | Point |
    | :---: | :---: |
    | A     | 4.00  |
    | A-    | 3.75  |
    | B+    | 3.50  |
    | B     | 3.00  |
    | B-    | 2.75  |
    | C+    | 2.50  |
    | C     | 2.00  |
    | C-    | 1.75  |
    | D+    | 1.50  |
    | D     | 1.00  |
    | F     | 0.00  |
    """)

st.divider()

# Previous Semester Inputs
cols = st.columns(2)
previous_cgpa = cols[0].number_input(
    label="Previous CGPA",
    help="Enter your CGPA up to the previous semester (Scale 0.00 - 4.00)",
    min_value=0.00,
    max_value=4.00,
    value=0.00,
    step=0.01,
)

previous_credit = cols[1].number_input(
    label="Previous Total Credits",
    help="Enter the total credits completed up to the previous semester",
    min_value=0.0,
    value=0.0,
    step=1.0, # Credits are usually whole numbers or 0.5 steps
)

# Current Semester Configuration
number_of_subjects = st.number_input(
    label="Number of Subjects This Semester",
    help="Enter the number of subjects you are taking this semester",
    min_value=1,
    max_value=20,
    value=5,
    step=1,
)

# Lists to store user inputs
current_grades = []
current_credits = []

st.subheader("Current Semester Subjects")

# Generate inputs for each subject
for i in range(int(number_of_subjects)):
    c1, c2 = st.columns([1, 1])
    
    with c1:
        grade = st.selectbox(
            label=f"Subject #{i + 1} Grade",
            options=grades,
            key=f"grade_{i}",
            index=0, # Default to A
        )
        current_grades.append(grade)

    with c2:
        credit = st.number_input(
            label=f"Subject #{i + 1} Credit",
            min_value=0.0,
            max_value=10.0,
            value=3.0, # Default credit usually around 3 or 4
            step=0.5,
            key=f"credit_{i}",
        )
        current_credits.append(credit)

st.divider()

if st.button("Calculate Results", type="primary", use_container_width=True):
    # Map grade letters to points
    grade_points_list = [grade_to_point[g] for g in current_grades]
    
    # 1. Calculate Semester GPA (Ignore previous data)
    semester_gpa = calculate_cgpa(
        grade_points_list, 
        current_credits, 
        previous_cgpa=0, 
        previous_credit=0
    )
    
    # 2. Calculate Cumulative CGPA (Include previous data)
    cumulative_cgpa = calculate_cgpa(
        grade_points_list, 
        current_credits, 
        previous_cgpa=previous_cgpa, 
        previous_credit=previous_credit
    )
    
    # Display Results
    res_col1, res_col2 = st.columns(2)
    
    with res_col1:
        st.info("Semester GPA")
        st.metric(label="Current GPA", value=f"{semester_gpa:.2f}")
        
    with res_col2:
        st.success("Cumulative CGPA")
        st.metric(label="Total CGPA", value=f"{cumulative_cgpa:.2f}")

    # Fun elements for high scores
    if cumulative_cgpa >= 3.5:
        st.balloons()
        st.success("Excellent work! Keep it up!")
    elif cumulative_cgpa >= 3.0:
        st.success("Good job!")