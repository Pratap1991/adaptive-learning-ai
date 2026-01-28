import streamlit as st
from learner_profile import get_student_profile, update_student_profile
from ai_recommender import recommend_next_topic
from quiz_data import QUIZZES
from ai_tutor import ai_feedback, explain_topic, generate_questions, ask_ai_tutor


st.set_page_config(page_title="Adaptive Learning AI", layout="wide")

if "ai_feedback" not in st.session_state:
    
    st.session_state.ai_feedback = ""

st.title("🎓 Adaptive Learning AI System")
st.subheader("AI that learns how YOU learn")

student_id = st.text_input("Enter Student ID")
course = st.selectbox("Select Course", ["Python", "Data Structures", "DBMS"])

LESSONS = {
    "Python": ["Variables", "Loops", "Functions"],
    "Data Structures": ["Arrays", "Stacks", "Queues"],
    "DBMS": ["Normalization", "SQL", "Transactions"]
}

if student_id and course:

    profile = get_student_profile(student_id)
    st.write("🧠 Your Profile:", profile)

    recommended = recommend_next_topic(profile, LESSONS[course])
    st.info(f"🤖 AI Recommends: {recommended}")

    st.write("📚 Available Lessons:")
    selected_topic = st.radio("Choose a topic to learn:", LESSONS[course])

    if selected_topic:

        use_ai_quiz = st.checkbox("🤖 Use AI-generated quiz instead of fixed quiz")
        difficulty = st.selectbox("Select Difficulty", ["easy", "medium", "hard"])

        # AI Explanation
        st.markdown("### 📘 AI Explanation")
        explanation = explain_topic(selected_topic, profile)
        st.write(explanation)

        # ============ AI GENERATED QUIZ (Feature 3 - Adaptive) ============
        if use_ai_quiz:
            st.markdown("### 🧠 AI Generated Quiz")

            ai_questions = generate_questions(selected_topic, difficulty)

            score = 0
            user_answers = []

            for i, q in enumerate(ai_questions):
                st.write(q["question"])
                ans = st.radio(f"Q{i+1}", q["options"], key=f"ai_{selected_topic}_{i}")
                user_answers.append(ans)

            if st.button("Submit AI Quiz"):
                for i, q in enumerate(ai_questions):
                    if user_answers[i] == q["answer"]:
                        score += 1

                st.success(f"Your AI Quiz Score: {score}/{len(ai_questions)}")

                if score / len(ai_questions) >= 0.6:
                    if selected_topic not in profile["strong"]:
                        profile["strong"].append(selected_topic)
                    if selected_topic in profile["weak"]:
                        profile["weak"].remove(selected_topic)
                else:
                    if selected_topic not in profile["weak"]:
                        profile["weak"].append(selected_topic)
                    if selected_topic in profile["strong"]:
                        profile["strong"].remove(selected_topic)

                update_student_profile(student_id, profile["weak"], profile["strong"])

                st.session_state.ai_feedback = ai_feedback(
                    selected_topic,
                    score,
                    profile["weak"],
                    profile["strong"]
                )

                st.rerun()

        # ============ STATIC QUIZ ============
        else:
            if selected_topic not in QUIZZES:
                st.warning("⚠️ Quiz not available for this topic yet.")
                st.stop()

            st.subheader(f"📝 Quiz: {selected_topic}")

            total = len(QUIZZES[selected_topic])
            score = 0
            user_answers = []

            for i, q in enumerate(QUIZZES[selected_topic]):
                st.write(q["question"])
                user_ans = st.radio(f"Q{i+1}", q["options"], key=f"{selected_topic}_{i}")
                user_answers.append(user_ans)

            if st.button("Submit Quiz"):
                for i, q in enumerate(QUIZZES[selected_topic]):
                    if user_answers[i] == q["answer"]:
                        score += 1

                st.success(f"Your Score: {score}/{total}")

                if score / total >= 0.6:
                    if selected_topic not in profile["strong"]:
                        profile["strong"].append(selected_topic)
                    if selected_topic in profile["weak"]:
                        profile["weak"].remove(selected_topic)
                else:
                    if selected_topic not in profile["weak"]:
                        profile["weak"].append(selected_topic)
                    if selected_topic in profile["strong"]:
                        profile["strong"].remove(selected_topic)

                update_student_profile(student_id, profile["weak"], profile["strong"])

                st.session_state.ai_feedback = ai_feedback(
                    selected_topic,
                    score,
                    profile["weak"],
                    profile["strong"]
                )

                st.rerun()

# AI Feedback display
# ================= Feature 4: Ask AI Tutor =================
st.markdown("## 💬 Ask AI Tutor")

user_question = st.text_input("Ask your doubt here (e.g., Explain loops in simple terms)")

if user_question and student_id and course:
    if selected_topic:
        with st.spinner("AI Tutor is thinking..."):
            tutor_response = ask_ai_tutor(user_question, selected_topic, profile)
        st.markdown("### 🤖 AI Tutor Response")
        st.write(tutor_response)


if st.session_state.ai_feedback:
    st.markdown("### 🤖 AI Tutor Feedback")
    st.write(st.session_state.ai_feedback)
