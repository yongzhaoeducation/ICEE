import streamlit as st
from google import genai

client = genai.Client()

st.set_page_config(page_title="Authentic Task Generator", layout="wide")

# Keep teacher input after button click
if "teacher_submitted" not in st.session_state:
    st.session_state.teacher_submitted = False

if "subject_input" not in st.session_state:
    st.session_state.subject_input = ""

st.title("🎓 Authentic Learning Task Creator")
st.write("Transform curriculum into real-world impact.")

# -------------------------
# STEP 1: TEACHER INPUT
# -------------------------
st.header("Step 1: Teacher Input")

with st.form("teacher_form"):
    teacher_text = st.text_area(
        "What knowledge, concept, or skill do you want students to learn?",
        placeholder="e.g. Newton's Laws of Motion, persuasive writing, data analysis, ecosystems...",
        height=120
    )
    teacher_submit = st.form_submit_button("Submit Teacher Input")

if teacher_submit:
    if teacher_text.strip():
        st.session_state.subject_input = teacher_text.strip()
        st.session_state.teacher_submitted = True
        st.success("Teacher input saved. Now continue to Step 2.")
    else:
        st.error("Please enter the teacher's learning goal before submitting.")

# Show saved teacher input
if st.session_state.teacher_submitted:
    st.info(f"Teacher goal: {st.session_state.subject_input}")

# -------------------------
# STEP 2: STUDENT PERSONALIZATION
# -------------------------
st.header("Step 2: Student Personalization")

col1, col2 = st.columns(2)

with col1:
    interests = st.text_input(
        "What are you passionate about?",
        placeholder="e.g. climate change, basketball, video games"
    )

with col2:
    resources = st.multiselect(
        "What resources do you have?",
        ["Smartphone/Camera", "Art Supplies", "Community Access", "Coding Skills", "Garden/Outdoor Space", "Other"]
    )

# -------------------------
# STEP 3: GENERATE TASK
# -------------------------
st.header("Step 3: Generate the Task")

if st.button("Generate My Authentic Task"):
    if not st.session_state.teacher_submitted:
        st.error("Please complete Step 1 and click 'Submit Teacher Input' first.")
    else:
        prompt = f"""
Act as an ICEE-YEE AI coach.

TEACHER CONTENT TO TEACH:
{st.session_state.subject_input}

STUDENT INTERESTS:
{interests}

STUDENT RESOURCES:
{resources}

Generate a task that follows these rules:
1. Authentic Problem: It must be a real-world problem that needs a solution.
2. Student Agency: The student must be able to refine the problem themselves.
3. Value to Others: The final product must help a specific audience or community.
4. Collaboration: Suggest how they could work with others (peers or experts).

Format the output with clear headings:
- The Challenge
- Why it Matters (Authenticity)
- Your Mission (Refining and solving the Problem)
- Community Impact (Value to Others)
- Potential Collaborators
"""

        with st.spinner("Designing your challenge..."):
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=prompt,
            )
            st.markdown("---")
            st.markdown(response.text)