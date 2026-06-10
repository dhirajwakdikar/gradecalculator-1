import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Grade Calculator",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background: linear-gradient(to right, #1e3c72, #2a5298);
}

.title {
    text-align:center;
    color:white;
    font-size:40px;
    font-weight:bold;
}

.result-box {
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:25px;
    font-weight:bold;
    color:white;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="title">🎓 Student Grade Calculator</p>',
            unsafe_allow_html=True)

st.write("### Enter Student Details")

name = st.text_input("Student Name")

col1, col2 = st.columns(2)

with col1:
    sub1 = st.number_input("English", 0, 100)
    sub2 = st.number_input("Mathematics", 0, 100)
    sub3 = st.number_input("Science", 0, 100)

with col2:
    sub4 = st.number_input("Computer", 0, 100)
    sub5 = st.number_input("Social Science", 0, 100)

if st.button("Calculate Grade", use_container_width=True):

    total = sub1 + sub2 + sub3 + sub4 + sub5
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
        color = "#28a745"

    elif percentage >= 80:
        grade = "A"
        color = "#17a2b8"

    elif percentage >= 70:
        grade = "B"
        color = "#ffc107"

    elif percentage >= 60:
        grade = "C"
        color = "#fd7e14"

    elif percentage >= 40:
        grade = "D"
        color = "#dc3545"

    else:
        grade = "F"
        color = "#6c757d"

    st.success(f"Student: {name}")

    st.metric("Total Marks", total)
    st.metric("Percentage", f"{percentage:.2f}%")

    st.markdown(
        f"""
        <div class="result-box" style="background:{color};">
        Grade : {grade}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.balloons()