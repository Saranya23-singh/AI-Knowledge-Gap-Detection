"""
app.py
AI-Powered Knowledge Gap Detection and Personalized Learning System
Multi-subject CS adaptive assessment, explainable knowledge-gap engine,
AI Tutor, targeted practice, and progress analytics in local Demo AI Mode.
"""

import pandas as pd
import streamlit as st

import ai
import database

# ---------------------------------------------------------------------------
# 1. DARK-MODE UI STYLING & STATUS HELPERS
# ---------------------------------------------------------------------------
DARK_CSS = """
<style>
    .stApp {
        background-color: #0e1117;
        color: #e6edf3;
    }
    section[data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    div[data-testid="stMetric"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 14px 16px;
    }
    .status-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
    }
    .badge-strong { background: rgba(34, 197, 94, 0.16); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.35); }
    .badge-practice { background: rgba(245, 158, 11, 0.16); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }
    .badge-gap { background: rgba(239, 68, 68, 0.16); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); }
    .badge-unassessed { background: rgba(148, 163, 184, 0.16); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.35); }
    .insight-card {
        background: linear-gradient(135deg, #161b22 0%, #1c2433 100%);
        border: 1px solid #30363d;
        border-left: 4px solid #3b82f6;
        border-radius: 10px;
        padding: 14px 18px;
        margin: 10px 0 18px 0;
    }
</style>
"""


def status_badge_html(status):
    """Return consistent color-coded HTML badge for concept status."""
    if status == "Strong":
        return '<span class="status-badge badge-strong">Strong</span>'
    if status == "Needs Practice":
        return '<span class="status-badge badge-practice">Needs Practice</span>'
    if status == "Knowledge Gap":
        return '<span class="status-badge badge-gap">Knowledge Gap</span>'
    return '<span class="status-badge badge-unassessed">Not Assessed</span>'


def status_label(status):
    """Return plain-text status with subtle color dot."""
    if status == "Strong":
        return "🟢 Strong"
    if status == "Needs Practice":
        return "🟡 Needs Practice"
    if status == "Knowledge Gap":
        return "🔴 Knowledge Gap"
    return "⚪ Not Assessed"


def init_session_state():
    """Initialize all Streamlit session_state keys cleanly."""
    defaults = {
        "student_name": "Alex",
        "last_student_name": "Alex",
        # Adaptive Assessment state
        "assessment_active": False,
        "assessment_subject": "Python Programming",
        "assessment_total": 6,
        "assessment_difficulty": "Medium",
        "assessment_asked": [],
        "assessment_current_q": None,
        "assessment_results": [],
        "assessment_last_feedback": None,
        "assessment_summary": None,
        "assessment_q_counter": 0,
        # Knowledge Gaps / Roadmap state
        "gap_inline_explanation": {},
        "learning_plan_data": None,
        # AI Tutor state
        "tutor_active_pair": None,
        "tutor_output": None,
        "tutor_practice_q": None,
        "tutor_practice_feedback": None,
        "tutor_practice_counter": 0,
        # Practice page state
        "practice_id": 0,
        "practice_subject": "All Subjects",
        "practice_mode": "Recommended for Me",
        "practice_questions": None,
        "practice_meta": None,
        "practice_before_map": {},
        "practice_completed": False,
        "practice_result": None,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def clear_student_session():
    """Reset transient UI caches when switching students."""
    st.session_state.assessment_active = False
    st.session_state.assessment_asked = []
    st.session_state.assessment_current_q = None
    st.session_state.assessment_results = []
    st.session_state.assessment_last_feedback = None
    st.session_state.assessment_summary = None
    st.session_state.gap_inline_explanation = {}
    st.session_state.learning_plan_data = None
    st.session_state.tutor_active_pair = None
    st.session_state.tutor_output = None
    st.session_state.tutor_practice_q = None
    st.session_state.tutor_practice_feedback = None
    st.session_state.practice_questions = None
    st.session_state.practice_meta = None
    st.session_state.practice_completed = False
    st.session_state.practice_result = None


# ---------------------------------------------------------------------------
# 2. PAGE: DASHBOARD
# ---------------------------------------------------------------------------
def render_dashboard(student_name):
    """Render the modern student learning analytics dashboard."""
    st.title("🧠 Knowledge Gap AI")
    st.caption("AI-powered adaptive learning and personalized skill analysis")
    st.markdown(f"**Student:** {student_name}  •  *Local AI Learning Engine*")

    responses = database.get_question_responses(student_name)
    history = database.get_quiz_history(student_name)
    gap_report = ai.detect_knowledge_gaps(responses)

    assessed = gap_report["assessed"]
    overall_mastery = (
        round(sum(c["mastery"] for c in assessed) / len(assessed), 1)
        if assessed
        else 0.0
    )

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("ASSESSMENTS COMPLETED", len(history))
    c2.metric("QUESTIONS ATTEMPTED", len(responses))
    c3.metric("OVERALL MASTERY", f"{overall_mastery}%" if assessed else "—")
    c4.metric("KNOWLEDGE GAPS", len(gap_report["gaps"]))
    c5.metric("STRONG CONCEPTS", len(gap_report["strong"]))

    if not responses:
        st.markdown(
            """
            <div class="insight-card">
                <strong>🤖 AI Learning Insight</strong><br>
                No assessments completed yet. Open <strong>📝 Assessment</strong> from the sidebar to take your first adaptive Computer Science assessment.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info(
            "Once you complete an assessment, this dashboard will display subject performance charts, "
            "detected knowledge gaps, and personalized study recommendations."
        )
        return

    # Dynamic AI Learning Insight
    insight_text = ai.get_learning_insight(responses, gap_report)
    st.markdown(
        f"""
        <div class="insight-card">
            <strong>🤖 AI Learning Insight</strong><br>
            {insight_text}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Subject Performance Chart + Recommended Next Step
    left_col, right_col = st.columns([3, 2])
    with left_col:
        st.subheader("Learning Performance Across Subjects")
        assessed_subjects = [
            s for s in gap_report["subject_summary"] if s["mastery"] is not None
        ]
        if assessed_subjects:
            chart_df = pd.DataFrame(
                {
                    "Subject": [s["subject"] for s in assessed_subjects],
                    "Mastery (%)": [s["mastery"] for s in assessed_subjects],
                }
            ).set_index("Subject")
            st.bar_chart(chart_df)

    with right_col:
        st.subheader("Recommended Next Step")
        rec = ai.recommend_next_topic(gap_report)
        with st.container(border=True):
            st.markdown(f"**Focus Topic:** {rec['subject']} → {rec['concept']}")
            st.markdown(status_badge_html(rec["status"]), unsafe_allow_html=True)
            st.write("")
            st.markdown(rec["action"])

    st.divider()

    # Knowledge Gap Overview (Weakest vs Strongest Assessed Concepts)
    st.subheader("Knowledge Gap Overview")
    w_col, s_col = st.columns(2)

    with w_col:
        st.markdown("**Priority Weakest Concepts**")
        weak_items = [c for c in assessed if c["mastery"] < 75][:5]
        if weak_items:
            for item in weak_items:
                with st.container(border=True):
                    top_r, top_b = st.columns([3, 1])
                    top_r.markdown(f"**{item['subject']} → {item['concept']}**")
                    top_b.markdown(
                        status_badge_html(item["status"]), unsafe_allow_html=True
                    )
                    st.progress(item["mastery"] / 100.0)
                    st.caption(f"Mastery: {item['mastery']}% • {item['reason']}")
        else:
            st.success("No weak concepts detected across assessed topics.")

    with s_col:
        st.markdown("**Strongest Assessed Concepts**")
        strong_items = sorted(
            gap_report["strong"], key=lambda x: x["mastery"], reverse=True
        )[:5]
        if strong_items:
            for item in strong_items:
                with st.container(border=True):
                    top_r, top_b = st.columns([3, 1])
                    top_r.markdown(f"**{item['subject']} → {item['concept']}**")
                    top_b.markdown(
                        status_badge_html(item["status"]), unsafe_allow_html=True
                    )
                    st.progress(item["mastery"] / 100.0)
                    st.caption(
                        f"Mastery: {item['mastery']}% • {item['correct']}/{item['attempted']} correct"
                    )
        else:
            st.info("Score 75%+ mastery on a concept to mark it Strong.")


# ---------------------------------------------------------------------------
# 3. PAGE: ADAPTIVE ASSESSMENT
# ---------------------------------------------------------------------------
def _start_new_assessment(subject, num_questions):
    """Initialize a fresh adaptive assessment starting at Medium difficulty."""
    first_q = ai.pick_adaptive_question(subject, "Medium", [])
    st.session_state.assessment_active = True
    st.session_state.assessment_subject = subject
    st.session_state.assessment_total = num_questions
    st.session_state.assessment_difficulty = "Medium"
    st.session_state.assessment_asked = [first_q] if first_q else []
    st.session_state.assessment_current_q = first_q
    st.session_state.assessment_results = []
    st.session_state.assessment_last_feedback = None
    st.session_state.assessment_summary = None
    st.session_state.assessment_q_counter += 1


def _next_difficulty(current, is_correct):
    """Step difficulty up on correct answers and down on incorrect answers."""
    order = ["Easy", "Medium", "Hard"]
    idx = order.index(current) if current in order else 1
    if is_correct:
        return order[min(idx + 1, 2)]
    return order[max(idx - 1, 0)]


def render_assessment(student_name):
    """Render adaptive multi-subject CS assessment."""
    st.title("📝 Adaptive Assessment")
    st.write(
        "Questions start at **Medium** difficulty and adapt dynamically based on your answers."
    )

    with st.container(border=True):
        c1, c2, c3 = st.columns([3, 2, 2])
        subject_choices = ["All Subjects"] + ai.ALL_SUBJECTS
        selected_subject = c1.selectbox("Select Subject", subject_choices)
        max_avail = len(
            [
                q
                for q in ai.QUESTION_BANK
                if selected_subject == "All Subjects"
                or q["subject"] == selected_subject
            ]
        )
        default_len = min(6, max_avail)
        num_questions = c2.slider(
            "Questions",
            min_value=4,
            max_value=min(10, max_avail),
            value=default_len,
        )
        c3.write("")
        c3.write("")
        if c3.button("🚀 Start Adaptive Assessment", type="primary"):
            _start_new_assessment(selected_subject, num_questions)
            st.rerun()

    # Show previous step adaptive feedback if active
    if st.session_state.assessment_last_feedback and st.session_state.assessment_active:
        fb = st.session_state.assessment_last_feedback
        if fb["is_correct"]:
            st.success(
                f"✅ Correct ({fb['prev_diff']})! Adaptive engine shifted next difficulty to **{fb['next_diff']}**."
            )
        else:
            st.warning(
                f"❌ Incorrect ({fb['prev_diff']}). Correct answer: `{fb['correct_answer']}` — "
                f"Adaptive engine adjusted difficulty to **{fb['next_diff']}**."
            )

    # Render active adaptive question
    if st.session_state.assessment_active and st.session_state.assessment_current_q:
        q = st.session_state.assessment_current_q
        q_num = len(st.session_state.assessment_results) + 1
        total_q = st.session_state.assessment_total

        st.progress((q_num - 1) / total_q)
        st.caption(
            f"Question {q_num} of {total_q}  •  Subject: **{q['subject']}**  •  "
            f"Concept: **{q['concept']}**  •  Adaptive Difficulty: **{q['difficulty']}**"
        )

        with st.container(border=True):
            st.markdown(f"#### Q{q_num}. {q['question']}")
            radio_key = (
                f"assess_q_{st.session_state.assessment_q_counter}_{q_num}"
            )
            choice = st.radio(
                "Choose your answer:",
                q["options"],
                index=None,
                key=radio_key,
            )

            if st.button("Submit Answer", type="primary"):
                if choice is None:
                    st.warning("Please select an option before continuing.")
                else:
                    is_correct = choice == q["answer"]
                    st.session_state.assessment_results.append(
                        {
                            "subject": q["subject"],
                            "concept": q["concept"],
                            "difficulty": q["difficulty"],
                            "question": q["question"],
                            "user_answer": choice,
                            "correct_answer": q["answer"],
                            "explanation": q["explanation"],
                            "is_correct": is_correct,
                        }
                    )

                    next_diff = _next_difficulty(q["difficulty"], is_correct)
                    st.session_state.assessment_difficulty = next_diff
                    st.session_state.assessment_last_feedback = {
                        "is_correct": is_correct,
                        "prev_diff": q["difficulty"],
                        "next_diff": next_diff,
                        "correct_answer": q["answer"],
                    }

                    # Check if assessment is complete
                    if len(st.session_state.assessment_results) >= total_q:
                        results = st.session_state.assessment_results
                        score = sum(1 for r in results if r["is_correct"])
                        database.save_quiz_attempt(
                            student_name=student_name,
                            score=score,
                            total_questions=len(results),
                            question_results=results,
                            subject=st.session_state.assessment_subject,
                            quiz_type="assessment",
                        )
                        st.session_state.assessment_summary = {
                            "subject": st.session_state.assessment_subject,
                            "score": score,
                            "total": len(results),
                            "percentage": round((score / len(results)) * 100, 1),
                            "results": results,
                        }
                        st.session_state.assessment_active = False
                        st.session_state.assessment_current_q = None
                    else:
                        nxt_q = ai.pick_adaptive_question(
                            st.session_state.assessment_subject,
                            next_diff,
                            st.session_state.assessment_asked,
                        )
                        if nxt_q is None:
                            results = st.session_state.assessment_results
                            score = sum(1 for r in results if r["is_correct"])
                            database.save_quiz_attempt(
                                student_name=student_name,
                                score=score,
                                total_questions=len(results),
                                question_results=results,
                                subject=st.session_state.assessment_subject,
                                quiz_type="assessment",
                            )
                            st.session_state.assessment_summary = {
                                "subject": st.session_state.assessment_subject,
                                "score": score,
                                "total": len(results),
                                "percentage": round((score / len(results)) * 100, 1),
                                "results": results,
                            }
                            st.session_state.assessment_active = False
                            st.session_state.assessment_current_q = None
                        else:
                            st.session_state.assessment_asked.append(nxt_q)
                            st.session_state.assessment_current_q = nxt_q
                            st.session_state.assessment_q_counter += 1
                    st.rerun()

    # Show completed assessment summary
    summary = st.session_state.assessment_summary
    if summary and not st.session_state.assessment_active:
        st.subheader("🎯 Assessment Completed")
        c1, c2, c3 = st.columns(3)
        c1.metric("Score", f"{summary['score']} / {summary['total']}")
        c2.metric("Accuracy", f"{summary['percentage']}%")
        c3.metric("Subject", summary["subject"])

        # Highlight updated gaps
        responses = database.get_question_responses(student_name)
        report = ai.detect_knowledge_gaps(responses)
        if report["gaps"]:
            for g in report["gaps"][:3]:
                st.error(
                    f"🔴 Knowledge Gap Detected: **{g['subject']} → {g['concept']}** "
                    f"({g['mastery']}%) — {g['reason']}"
                )
        else:
            st.success("Great work! No critical Knowledge Gaps (<50%) detected.")

        with st.expander("📋 Question-by-Question Review & Adaptive Path", expanded=True):
            for idx, item in enumerate(summary["results"], start=1):
                icon = "✅" if item["is_correct"] else "❌"
                st.markdown(
                    f"{icon} **Q{idx}** [{item['subject']} • {item['concept']} • {item['difficulty']}]: {item['question']}"
                )
                st.write(
                    f"Your answer: `{item['user_answer']}` | Correct answer: `{item['correct_answer']}`"
                )
                st.caption(f"Explanation: {item['explanation']}")


# ---------------------------------------------------------------------------
# 4. PAGE: KNOWLEDGE GAPS & PERSONALIZED LEARNING ROADMAP
# ---------------------------------------------------------------------------
def render_knowledge_gaps(student_name):
    """Render explainable knowledge gaps, inline AI explanation, and learning roadmap."""
    st.title("🧠 Knowledge Gap Analysis & Learning Plan")
    st.caption(
        "Knowledge Score = 70% Quiz Accuracy + 20% Difficulty Performance + 10% Improvement/Attempt Factor"
    )

    responses = database.get_question_responses(student_name)
    subject_filter = st.selectbox(
        "Filter by Subject", ["All Subjects"] + ai.ALL_SUBJECTS
    )
    report = ai.detect_knowledge_gaps(responses, subject_filter=subject_filter)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Strong (75–100%)", len(report["strong"]))
    c2.metric("Needs Practice (50–74%)", len(report["needs_practice"]))
    c3.metric("Knowledge Gaps (<50%)", len(report["gaps"]))
    c4.metric("Not Assessed", len(report["not_assessed"]))

    if not report["assessed"]:
        st.info(
            f"No concepts assessed yet for **{subject_filter}**. "
            "Take an assessment in **📝 Assessment** first—untested concepts stay marked as **Not Assessed** rather than 0%."
        )
    else:
        st.subheader("Explainable Concept Mastery")
        for item in report["assessed"]:
            with st.container(border=True):
                col1, col2, col3 = st.columns([3, 3, 2])
                col1.markdown(f"**{item['subject']} → {item['concept']}**")
                col1.caption(item["reason"])
                col2.progress(item["mastery"] / 100.0)
                col2.caption(
                    f"Score: {item['mastery']}%  •  {item['correct']}/{item['attempted']} correct"
                )
                col3.markdown(
                    status_badge_html(item["status"]), unsafe_allow_html=True
                )

        # Working "Explain This Concept with AI" right inside Knowledge Gaps
        st.divider()
        st.subheader("Quick AI Concept Explanation")
        explain_options = [
            f"{c['subject']} | {c['concept']}" for c in report["assessed"]
        ]
        chosen_pair = st.selectbox(
            "Select an assessed concept to explain:",
            explain_options,
        )
        chosen_subj, chosen_concept = chosen_pair.split(" | ", 1)
        chosen_info = next(
            c
            for c in report["assessed"]
            if c["subject"] == chosen_subj and c["concept"] == chosen_concept
        )

        if st.button("✨ Explain This Concept with AI", type="primary"):
            explanation_md = ai.explain_concept(
                chosen_subj, chosen_concept, mode="explain", mastery_info=chosen_info
            )
            st.session_state.gap_inline_explanation[chosen_pair] = explanation_md

        if chosen_pair in st.session_state.gap_inline_explanation:
            with st.container(border=True):
                st.markdown(st.session_state.gap_inline_explanation[chosen_pair])

    if report["not_assessed"]:
        with st.expander(
            f"⚪ Not Assessed Concepts ({len(report['not_assessed'])})", expanded=False
        ):
            for item in report["not_assessed"]:
                st.write(
                    f"- **{item['subject']} → {item['concept']}** — ⚪ Not Assessed"
                )

    st.divider()

    # Personalized Learning Plan ("YOUR PERSONALIZED LEARNING ROADMAP")
    st.subheader("🗺️ YOUR PERSONALIZED LEARNING ROADMAP")
    st.write(
        "Generates a prioritized study plan using your actual quiz scores, weak concepts, and missed difficulties."
    )
    if st.button("📅 Generate AI Learning Plan", type="primary"):
        full_report = ai.detect_knowledge_gaps(responses)
        st.session_state.learning_plan_data = ai.generate_learning_plan(
            full_report, responses
        )

    plan = st.session_state.learning_plan_data
    if plan:
        if not plan["has_data"]:
            st.info(plan["markdown"])
        else:
            for step in plan["steps"]:
                with st.container(border=True):
                    h1, h2 = st.columns([3, 1])
                    h1.markdown(f"#### {step['priority']}")
                    h2.markdown(
                        status_badge_html(step["status"]), unsafe_allow_html=True
                    )
                    st.write(f"**Subject:** {step['subject']}")
                    st.write(f"**Concept:** {step['concept']}")
                    st.write(f"**Current Mastery:** {step['mastery']}%")
                    st.write(f"**Why this was selected:** {step['why_selected']}")
                    st.markdown("**What to study:**")
                    for b in step["what_to_study"]:
                        st.write(f"- {b}")
                    st.write(f"**Recommended activity:** {step['recommended_activity']}")
                    st.write(f"**Practice target:** {step['practice_target']}")

            m1, m2 = st.columns(2)
            m1.metric("Estimated study time", plan["estimated_time"])
            m2.info(
                f"**Recommended next assessment:** {plan['recommended_next_assessment']}"
            )
            st.success(f"**Overall recommendation:** {plan['overall_recommendation']}")


# ---------------------------------------------------------------------------
# 5. PAGE: AI TUTOR
# ---------------------------------------------------------------------------
def render_ai_tutor(student_name):
    """Interactive multi-mode Local AI Tutor across all 8 subjects and 56 concepts."""
    st.title("✨ AI Tutor")
    st.write(
        "Select any Computer Science subject and concept, then choose how you want the Local AI Learning Engine to teach it."
    )

    responses = database.get_question_responses(student_name)
    gap_report = ai.detect_knowledge_gaps(responses)

    # Smart default: preselect weakest concept on initial visit
    default_subject = ai.ALL_SUBJECTS[0]
    default_concept = ai.SUBJECT_CONCEPTS[default_subject][0]
    if gap_report["gaps"]:
        default_subject = gap_report["gaps"][0]["subject"]
        default_concept = gap_report["gaps"][0]["concept"]
    elif gap_report["needs_practice"]:
        default_subject = gap_report["needs_practice"][0]["subject"]
        default_concept = gap_report["needs_practice"][0]["concept"]

    if "tutor_subject_select" not in st.session_state:
        st.session_state.tutor_subject_select = default_subject
    if "tutor_concept_select" not in st.session_state:
        st.session_state.tutor_concept_select = default_concept

    c1, c2 = st.columns(2)
    subject = c1.selectbox(
        "Subject",
        ai.ALL_SUBJECTS,
        key="tutor_subject_select",
    )
    concepts_for_subj = ai.SUBJECT_CONCEPTS[subject]
    if st.session_state.tutor_concept_select not in concepts_for_subj:
        st.session_state.tutor_concept_select = concepts_for_subj[0]
    concept = c2.selectbox(
        "Concept",
        concepts_for_subj,
        key="tutor_concept_select",
    )

    # Clear stale output if user switched to a different Subject/Concept
    current_pair = (subject, concept)
    if st.session_state.tutor_active_pair != current_pair:
        st.session_state.tutor_active_pair = current_pair
        st.session_state.tutor_output = None
        st.session_state.tutor_practice_q = None
        st.session_state.tutor_practice_feedback = None

    mastery_info = next(
        (
            c
            for c in gap_report["assessed"]
            if c["subject"] == subject and c["concept"] == concept
        ),
        None,
    )

    st.write("")
    b1, b2, b3, b4, b5 = st.columns(5)
    if b1.button("Explain Concept", type="primary"):
        st.session_state.tutor_output = ai.explain_concept(
            subject, concept, mode="explain", mastery_info=mastery_info
        )
        st.session_state.tutor_practice_q = None
    if b2.button("Give Example"):
        st.session_state.tutor_output = ai.explain_concept(
            subject, concept, mode="example", mastery_info=mastery_info
        )
        st.session_state.tutor_practice_q = None
    if b3.button("Explain Like I'm a Beginner"):
        st.session_state.tutor_output = ai.explain_concept(
            subject, concept, mode="beginner", mastery_info=mastery_info
        )
        st.session_state.tutor_practice_q = None
    if b4.button("Show Common Mistakes"):
        st.session_state.tutor_output = ai.explain_concept(
            subject, concept, mode="mistakes", mastery_info=mastery_info
        )
        st.session_state.tutor_practice_q = None
    if b5.button("Give Practice Question"):
        st.session_state.tutor_practice_q = ai.explain_concept(
            subject, concept, mode="practice_question", mastery_info=mastery_info
        )
        st.session_state.tutor_practice_feedback = None
        st.session_state.tutor_practice_counter += 1

    if st.session_state.tutor_output:
        with st.container(border=True):
            st.markdown(st.session_state.tutor_output)

    pq = st.session_state.tutor_practice_q
    if pq:
        with st.container(border=True):
            st.markdown(
                f"### Interactive Practice Question: {pq['concept']} ({pq['difficulty']})"
            )
            st.markdown(pq["question"])
            ans = st.radio(
                "Select your answer:",
                pq["options"],
                index=None,
                key=f"tutor_pq_{st.session_state.tutor_practice_counter}",
            )
            if st.button("Check Answer"):
                if ans is None:
                    st.warning("Please select an option.")
                elif ans == pq["answer"]:
                    st.session_state.tutor_practice_feedback = (
                        True,
                        f"Correct! Explanation: {pq['explanation']}",
                    )
                else:
                    st.session_state.tutor_practice_feedback = (
                        False,
                        f"Incorrect. Your answer: `{ans}` | Correct answer: `{pq['answer']}`. Explanation: {pq['explanation']}",
                    )

            if st.session_state.tutor_practice_feedback:
                ok, msg = st.session_state.tutor_practice_feedback
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)


# ---------------------------------------------------------------------------
# 6. PAGE: TARGETED PRACTICE
# ---------------------------------------------------------------------------
def _prepare_practice_test(
    student_name, subject, mode, difficulty, num_questions, focus_concept=None
):
    """Build a non-duplicate randomized practice test and store it in session_state."""
    responses = database.get_question_responses(student_name)
    report = ai.detect_knowledge_gaps(responses)
    pack = ai.generate_practice_test(
        ai.QUESTION_BANK,
        responses,
        subject=subject,
        mode=mode,
        difficulty=difficulty,
        num_questions=num_questions,
        focus_concept=focus_concept,
    )
    questions = pack["questions"]

    before_map = {}
    for q in questions:
        key = (q["subject"], q["concept"])
        match = next(
            (
                c
                for c in report["assessed"]
                if c["subject"] == q["subject"] and c["concept"] == q["concept"]
            ),
            None,
        )
        before_map[key] = match["mastery"] if match else None

    st.session_state.practice_id += 1
    st.session_state.practice_subject = subject
    st.session_state.practice_mode = mode
    st.session_state.practice_questions = questions
    st.session_state.practice_meta = pack
    st.session_state.practice_before_map = before_map
    st.session_state.practice_completed = False
    st.session_state.practice_result = None


def render_practice(student_name):
    """Render Targeted Practice with Recommended/Specific/Mixed modes and SQLite persistence."""
    st.title("🎯 TARGETED PRACTICE")
    st.write(
        "Automatically targets your weakest assessed concepts, updates SQLite mastery, and provides instant AI feedback."
    )

    responses = database.get_question_responses(student_name)
    report = ai.detect_knowledge_gaps(responses)

    # Weakest assessed concepts summary
    weak_assessed = report["gaps"] + report["needs_practice"]
    if weak_assessed:
        weak_summary = ", ".join(
            f"**{c['subject']} → {c['concept']}** ({c['mastery']}%)"
            for c in weak_assessed[:3]
        )
        st.info(f"Detected Weakest Assessed Concepts: {weak_summary}")
    else:
        st.info(
            "No weak concepts detected yet — generating balanced practice tests until gaps appear."
        )

    with st.container(border=True):
        c1, c2, c3, c4 = st.columns([3, 3, 2, 2])
        subj = c1.selectbox(
            "Subject",
            ["All Subjects"] + ai.ALL_SUBJECTS,
            key="prac_subject_select",
        )
        mode = c2.selectbox(
            "Practice Mode",
            ["Recommended for Me", "Specific Concept", "Mixed Practice"],
            key="prac_mode_select",
        )
        num_q = c3.selectbox(
            "Number of Questions",
            [5, 10],
            key="prac_num_select",
        )
        diff = c4.selectbox(
            "Difficulty",
            ["Adaptive", "Easy", "Medium", "Hard"],
            key="prac_diff_select",
        )

        focus_concept = None
        if mode == "Specific Concept":
            if subj == "All Subjects":
                concept_choices = sorted(
                    {c for clist in ai.SUBJECT_CONCEPTS.values() for c in clist}
                )
            else:
                concept_choices = ai.SUBJECT_CONCEPTS[subj]
            focus_concept = st.selectbox(
                "Select Specific Concept",
                concept_choices,
                key="prac_concept_select",
            )

        if st.button("🚀 Generate Practice Test", type="primary"):
            _prepare_practice_test(
                student_name, subj, mode, diff, num_q, focus_concept=focus_concept
            )
            st.rerun()

    questions = st.session_state.practice_questions
    if not questions:
        st.caption(
            "Choose your Subject, Practice Mode, Number of Questions, and Difficulty above, then click **Generate Practice Test**."
        )
        return

    meta = st.session_state.practice_meta or {}
    if meta.get("note"):
        st.caption(meta["note"])

    pid = st.session_state.practice_id

    if not st.session_state.practice_completed:
        with st.form(f"practice_form_{pid}"):
            user_answers = []
            for idx, q in enumerate(questions, start=1):
                st.markdown(f"**Q{idx}.** {q['question']}")
                st.caption(
                    f"{q['subject']}  •  {q['concept']}  •  Difficulty: {q['difficulty']}"
                )
                ans = st.radio(
                    label=f"Practice Q{idx}",
                    options=q["options"],
                    index=None,
                    key=f"prac_{pid}_{q['id']}",
                    label_visibility="collapsed",
                )
                user_answers.append(ans)
                st.divider()

            submitted = st.form_submit_button("✅ Submit Practice Test", type="primary")

        if submitted:
            if any(a is None for a in user_answers):
                st.warning(
                    f"Please answer all {len(questions)} questions before submitting."
                )
            else:
                score = 0
                results = []
                for q, ans in zip(questions, user_answers):
                    is_correct = ans == q["answer"]
                    if is_correct:
                        score += 1
                    results.append(
                        {
                            "subject": q["subject"],
                            "concept": q["concept"],
                            "difficulty": q["difficulty"],
                            "question": q["question"],
                            "user_answer": ans,
                            "correct_answer": q["answer"],
                            "explanation": q["explanation"],
                            "is_correct": is_correct,
                        }
                    )

                database.save_quiz_attempt(
                    student_name=student_name,
                    score=score,
                    total_questions=len(questions),
                    question_results=results,
                    subject=st.session_state.practice_subject,
                    quiz_type="practice",
                    focus_concept=results[0]["concept"] if results else None,
                )

                updated_responses = database.get_question_responses(student_name)
                updated_report = ai.detect_knowledge_gaps(updated_responses)
                before_map = st.session_state.practice_before_map

                deltas = []
                seen_keys = set()
                for r in results:
                    key = (r["subject"], r["concept"])
                    if key in seen_keys:
                        continue
                    seen_keys.add(key)
                    after_item = next(
                        (
                            c
                            for c in updated_report["assessed"]
                            if c["subject"] == r["subject"]
                            and c["concept"] == r["concept"]
                        ),
                        None,
                    )
                    deltas.append(
                        {
                            "concept": f"{r['subject']} → {r['concept']}",
                            "before": before_map.get(key),
                            "after": after_item["mastery"] if after_item else None,
                            "status": after_item["status"] if after_item else "Not Assessed",
                        }
                    )

                st.session_state.practice_completed = True
                st.session_state.practice_result = {
                    "score": score,
                    "total": len(questions),
                    "percentage": round((score / len(questions)) * 100, 1),
                    "results": results,
                    "deltas": deltas,
                    "insight": ai.generate_practice_insight(results),
                    "updated_report": updated_report,
                }
                # Refresh learning plan if one was already generated so pages stay connected
                if st.session_state.learning_plan_data is not None:
                    st.session_state.learning_plan_data = ai.generate_learning_plan(
                        updated_report, updated_responses
                    )
                st.rerun()

    p_res = st.session_state.practice_result
    if p_res and st.session_state.practice_completed:
        st.subheader("PRACTICE RESULTS")
        m1, m2 = st.columns(2)
        m1.metric("Score", f"{p_res['score']}/{p_res['total']}")
        m2.metric("Accuracy", f"{p_res['percentage']}%")

        st.markdown(
            f"""
            <div class="insight-card">
                <strong>🤖 AI Practice Insight</strong><br>
                {p_res['insight']}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Answer-by-answer feedback
        for idx, item in enumerate(p_res["results"], start=1):
            if item["is_correct"]:
                st.success(
                    f"**Q{idx} ({item['subject']} → {item['concept']}) — Correct**\n\n"
                    f"Explanation: {item['explanation']}"
                )
            else:
                st.error(
                    f"**Q{idx} ({item['subject']} → {item['concept']}) — Incorrect**\n\n"
                    f"Your answer: `{item['user_answer']}`\n\n"
                    f"Correct answer: `{item['correct_answer']}`\n\n"
                    f"Explanation: {item['explanation']}"
                )

        # Updated mastery breakdown across Strong / Needs Practice / Knowledge Gaps
        upd = p_res["updated_report"]
        st.subheader("Updated Concept Classification")
        b1, b2, b3 = st.columns(3)
        with b1:
            st.markdown("**🟢 Strong Concepts**")
            if upd["strong"]:
                for c in upd["strong"][:5]:
                    st.write(f"- {c['concept']} ({c['mastery']}%)")
            else:
                st.caption("None yet")
        with b2:
            st.markdown("**🟡 Needs Practice**")
            if upd["needs_practice"]:
                for c in upd["needs_practice"][:5]:
                    st.write(f"- {c['concept']} ({c['mastery']}%)")
            else:
                st.caption("None")
        with b3:
            st.markdown("**🔴 Knowledge Gaps**")
            if upd["gaps"]:
                for c in upd["gaps"][:5]:
                    st.write(f"- {c['concept']} ({c['mastery']}%)")
            else:
                st.caption("None")

        st.markdown("**Mastery Changes From This Test:**")
        for d in p_res["deltas"]:
            before_str = (
                f"{d['before']}%" if d["before"] is not None else "Not Assessed"
            )
            after_str = f"{d['after']}%" if d["after"] is not None else "—"
            st.write(f"- **{d['concept']}**: {before_str} → **{after_str}** ({d['status']})")


# ---------------------------------------------------------------------------
# 7. PAGE: PROGRESS
# ---------------------------------------------------------------------------
def render_progress(student_name):
    """Render comprehensive student analytics, charts, and historical log."""
    st.title("📊 Learning Progress")
    st.write("Track mastery, subject performance, concept growth, and historical attempts.")

    responses = database.get_question_responses(student_name)
    history = database.get_quiz_history(student_name)
    report = ai.detect_knowledge_gaps(responses)

    if not history:
        st.info("No learning history yet. Complete an assessment in **📝 Assessment** first.")
        return

    assessed = report["assessed"]
    overall_mastery = (
        round(sum(c["mastery"] for c in assessed) / len(assessed), 1)
        if assessed
        else 0.0
    )
    total_q = len(responses)
    correct_q = sum(1 for r in responses if r["is_correct"])

    r1_c1, r1_c2, r1_c3, r1_c4 = st.columns(4)
    r1_c1.metric("Overall Mastery", f"{overall_mastery}%")
    r1_c2.metric("Assessments Completed", len(history))
    r1_c3.metric("Questions Attempted", total_q)
    r1_c4.metric("Correct Answers", correct_q)

    r2_c1, r2_c2, r2_c3 = st.columns(3)
    r2_c1.metric("Strong Concepts", len(report["strong"]))
    r2_c2.metric("Needs Practice", len(report["needs_practice"]))
    r2_c3.metric("Knowledge Gaps", len(report["gaps"]))

    st.divider()

    ch1, ch2 = st.columns(2)
    with ch1:
        st.subheader("Subject Performance")
        assessed_subjs = [
            s for s in report["subject_summary"] if s["mastery"] is not None
        ]
        if assessed_subjs:
            subj_df = pd.DataFrame(
                {
                    "Subject": [s["subject"] for s in assessed_subjs],
                    "Mastery (%)": [s["mastery"] for s in assessed_subjs],
                }
            ).set_index("Subject")
            st.bar_chart(subj_df)

    with ch2:
        st.subheader("Progress Over Attempts")
        hist_df = pd.DataFrame(
            {
                "Attempt": [f"#{i + 1}" for i in range(len(history))],
                "Accuracy (%)": [row["percentage"] for row in history],
            }
        ).set_index("Attempt")
        st.line_chart(hist_df)

    st.subheader("Concept Mastery Breakdown")
    if assessed:
        concept_df = pd.DataFrame(
            {
                "Concept": [f"{c['subject']}: {c['concept']}" for c in assessed],
                "Mastery (%)": [c["mastery"] for c in assessed],
            }
        ).set_index("Concept")
        st.bar_chart(concept_df)

    st.subheader("Attempt History")
    table_rows = [
        {
            "Date": row["created_at"],
            "Subject": row.get("subject", "Python Programming"),
            "Mode": row["quiz_type"].title(),
            "Score": f"{row['score']} / {row['total_questions']}",
            "Accuracy": f"{row['percentage']}%",
            "Weakest / Focus Topic": row["focus_concept"] or row["weakest_concept"],
        }
        for row in reversed(history)
    ]
    st.dataframe(table_rows, width="stretch", hide_index=True)


# ---------------------------------------------------------------------------
# 8. MAIN APPLICATION ENTRYPOINT
# ---------------------------------------------------------------------------
def main():
    st.set_page_config(
        page_title="Knowledge Gap AI",
        page_icon="🧠",
        layout="wide",
    )
    st.markdown(DARK_CSS, unsafe_allow_html=True)

    database.init_db()
    init_session_state()

    st.sidebar.title("🧠 Knowledge Gap AI")

    student_input = st.sidebar.text_input(
        "👤 Student Name",
        value=st.session_state.student_name,
        placeholder="Enter student name",
    )
    student_name = student_input.strip() or "Student"
    if student_name != st.session_state.last_student_name:
        st.session_state.student_name = student_name
        st.session_state.last_student_name = student_name
        clear_student_session()

    page = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📝 Assessment",
            "🧠 Knowledge Gaps",
            "✨ AI Tutor",
            "🎯 Practice",
            "📊 Progress",
        ],
    )

    st.sidebar.divider()
    st.sidebar.caption("Local AI Demo Mode • No API required")

    if page == "🏠 Dashboard":
        render_dashboard(student_name)
    elif page == "📝 Assessment":
        render_assessment(student_name)
    elif page == "🧠 Knowledge Gaps":
        render_knowledge_gaps(student_name)
    elif page == "✨ AI Tutor":
        render_ai_tutor(student_name)
    elif page == "🎯 Practice":
        render_practice(student_name)
    elif page == "📊 Progress":
        render_progress(student_name)


if __name__ == "__main__":
    main()
