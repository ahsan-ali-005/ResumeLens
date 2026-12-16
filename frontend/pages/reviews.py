import html
import streamlit as st
from datetime import datetime
from services.resume_service import get_resumes
from services.review_service import get_resume_reviews, get_review


# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def normalize_list(data, key):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        return data.get(key, [])

    return []


def format_date(value):
    if not value:
        return "—"

    try:
        date = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return date.strftime("%d %b %Y, %I:%M %p")
    except (ValueError, TypeError, AttributeError):
        return str(value)


def safe_text(value):
    return html.escape(str(value or ""))


def render_review_styles():
    st.markdown(
        """
        <style>
        .review-page {
            color: #172554;
        }

        .review-subtitle {
            color: #8490A5;
            font-size: 14px;
            margin-top: -8px;
            margin-bottom: 22px;
        }

        .review-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
            margin: 10px 0 18px;
        }

        .review-tag {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 600;
            background: #F0EEFF;
            color: #635BFF;
            border: 1px solid #E6E2FF;
            overflow-wrap: anywhere;
        }

        .review-tag.missing {
            background: #FFF4F2;
            color: #C24132;
            border-color: #FCE0DC;
        }

        .review-card {
            background: #FFFFFF;
            border: 1px solid #E8EAF2;
            border-radius: 14px;
            padding: 20px;
            margin: 10px 0;
        }

        .review-card-title {
            color: #172554;
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 5px;
        }

        .review-muted {
            color: #8490A5;
            font-size: 12px;
        }

        .priority {
            display: inline-block;
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
        }

        .priority.high {
            background: #FFF0ED;
            color: #C24132;
        }

        .priority.medium {
            background: #FFF7E6;
            color: #A16207;
        }

        .priority.low {
            background: #EAF8F0;
            color: #168653;
        }

        @media (max-width: 640px) {
            .block-container {
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }

            [data-testid="stHorizontalBlock"] {
                flex-wrap: wrap !important;
                gap: 0.75rem !important;
            }

            [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
                flex: 1 1 100% !important;
                min-width: 100% !important;
                width: 100% !important;
            }

            .review-card {
                padding: 15px;
            }

            h1 {
                font-size: 1.7rem !important;
            }

            h2 {
                font-size: 1.4rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def render_tags(items, missing=False):
    if not items:
        st.caption("None reported.")
        return

    tags = "".join(
        f'<span class="review-tag {"missing" if missing else ""}">'
        f'{safe_text(item)}</span>'
        for item in items
    )

    st.markdown(
        f'<div class="review-tags">{tags}</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# REVIEW DETAILS
# Automatically refreshes while the page is open.
# --------------------------------------------------

@st.fragment(run_every="3s")
def show_review_details(review_id):

    try:
        review = get_review(review_id)

        status = review.get("status", "unknown")

        st.markdown("---")

        if st.button("← Back to Review History", key="back_review_history"):
            st.session_state.pop("selected_review_id", None)
            st.rerun()

        st.title("Review Details")
        st.caption(f"Target Job: {review.get('target_job', '—')}")

        if status == "pending":
            st.info("Your AI review is being processed. This page will update automatically.")
            st.progress(0.65, text="Analyzing your resume...")
            return

        if status == "failed":
            st.error("This review could not be completed.")

            if review.get("error"):
                st.write(review["error"])

            return

        if status != "done":
            st.warning(f"Review status: {status}")
            return

        details = review.get("details") or {}
        score = review.get("overall_score")

        # OVERALL SCORE
        st.markdown("## Overall Performance")

        score_col, job_col = st.columns(2)

        with score_col:
            if score is not None:
                st.metric("Overall Score", f"{score}/10")
            else:
                st.metric("Overall Score", "—")

        with job_col:
            st.metric("Target Role", review.get("target_job", "—"))

        st.markdown("---")

        # AI SUMMARY
        st.markdown("## AI Summary")
        st.markdown(
            f'<div class="review-card">{safe_text(details.get("summary", "No summary available."))}</div>',
            unsafe_allow_html=True
        )

        # STRENGTHS AND WEAKNESSES
        st.markdown("## Resume Insights")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Strengths")
            strengths = details.get("strengths", [])

            if strengths:
                for item in strengths:
                    st.markdown(f"- {item}")
            else:
                st.caption("No strengths reported.")

        with col2:
            st.markdown("### Areas to Improve")
            weaknesses = details.get("weaknesses", [])

            if weaknesses:
                for item in weaknesses:
                    st.markdown(f"- {item}")
            else:
                st.caption("No weaknesses reported.")

        # MISSING SKILLS
        st.markdown("---")
        st.markdown("## Missing Skills")

        missing_skills = details.get("missing_skills", [])
        render_tags(missing_skills, missing=True)

        # KEYWORD MATCH
        st.markdown("---")
        st.markdown("## Keyword Match")

        keyword_match = details.get("keyword_match") or {}

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Matched Keywords")
            render_tags(keyword_match.get("matched", []))

        with col2:
            st.markdown("### Missing Keywords")
            render_tags(keyword_match.get("missing", []), missing=True)

        # SECTION FEEDBACK
        st.markdown("---")
        st.markdown("## Section Feedback")

        section_feedback = details.get("section_feedback", [])

        if not section_feedback:
            st.info("No section feedback available.")

        for section in section_feedback:
            section_name = section.get("section", "Section").title()
            section_score = section.get("score", 0)
            comment = section.get("comment", "No feedback available.")

            with st.expander(section_name, expanded=False):
                st.metric("Section Score", f"{section_score}/10")

                try:
                    progress = max(0.0, min(float(section_score) / 10, 1.0))
                    st.progress(progress)
                except (ValueError, TypeError):
                    pass

                st.write(comment)

        # IMPROVEMENT SUGGESTIONS
        st.markdown("---")
        st.markdown("## Improvement Suggestions")

        suggestions = details.get("suggestions", [])

        if not suggestions:
            st.info("No improvement suggestions available.")

        for index, suggestion in enumerate(suggestions, start=1):
            issue = suggestion.get("issue", "Improvement")
            priority = str(suggestion.get("priority", "medium")).lower()
            section = suggestion.get("section", "general")
            fix = suggestion.get("fix", "No recommendation available.")

            if priority not in ["high", "medium", "low"]:
                priority = "medium"

            with st.container(border=True):
                st.markdown(f"**{index}. {issue}**")

                st.markdown(
                    f'<span class="priority {priority}">'
                    f'{priority.upper()} PRIORITY</span>',
                    unsafe_allow_html=True
                )

                st.caption(f"Section: {section.title()}")

                st.markdown("**Recommended Fix**")
                st.write(fix)

        # JOB DESCRIPTION
        with st.expander("View Original Job Description"):
            st.write(review.get("job_description", "Not available."))

    except Exception as e:
        st.error(f"Unable to load review details: {e}")


# --------------------------------------------------
# REVIEW HISTORY
# Automatically refreshes while the page is open.
# --------------------------------------------------

@st.fragment(run_every="3s")
def render_review_history(resume_id):

    try:
        reviews_data = get_resume_reviews(resume_id)
        reviews = normalize_list(reviews_data, "reviews")

        if not reviews:
            st.info("No reviews found for this resume.")
            return

        st.markdown(f"### {len(reviews)} Reviews")

        for review in reviews:
            review_id = review.get("id")
            target_job = review.get("target_job", "Untitled Job")
            status = review.get("status", "unknown")
            score = review.get("overall_score")
            created_at = format_date(review.get("created_at"))

            with st.container(border=True):

                st.markdown(f"**{target_job}**")
                st.caption(f"Created: {created_at}")

                col1, col2 = st.columns(2)

                with col1:
                    if status == "done":
                        st.success("Completed")
                    elif status == "pending":
                        st.info("Processing")
                    elif status == "failed":
                        st.error("Failed")
                    else:
                        st.caption(f"Status: {status}")

                with col2:
                    if score is not None:
                        st.metric("Score", f"{score}/10")
                    else:
                        st.caption("Score: —")

                if st.button(
                    "View Full Review",
                    key=f"view_review_{review_id}",
                    disabled=not review_id,
                    use_container_width=True
                ):
                    st.session_state["selected_review_id"] = str(review_id)
                    st.rerun()

    except Exception as e:
        st.error(f"Unable to load review history: {e}")


# --------------------------------------------------
# MAIN PAGE
# --------------------------------------------------

def show_reviews_page():

    render_review_styles()

    st.title("Review History")
    st.markdown(
        '<p class="review-subtitle">'
        'View and manage your previous AI resume reviews.'
        '</p>',
        unsafe_allow_html=True
    )

    if st.button("← My Resumes"):
        st.session_state.pop("selected_review_id", None)
        st.session_state["page"] = "resumes"
        st.rerun()

    selected_review_id = st.session_state.get("selected_review_id")

    if selected_review_id:
        show_review_details(selected_review_id)
        return

    try:
        resumes_data = get_resumes()
        resumes = normalize_list(resumes_data, "resumes")

        if not resumes:
            st.info("You haven't uploaded any resumes yet.")

            if st.button("Go to My Resumes", type="primary"):
                st.session_state["page"] = "resumes"
                st.rerun()

            return

        resume_options = {
            resume.get("filename", f"Resume {resume.get('id')}"): resume.get("id")
            for resume in resumes
            if resume.get("id")
        }

        if not resume_options:
            st.warning("No valid resume records were found.")
            return

        saved_resume_id = st.session_state.get("selected_resume_id")

        default_resume_name = next(
            (
                name for name, resume_id in resume_options.items()
                if str(resume_id) == str(saved_resume_id)
            ),
            list(resume_options.keys())[0]
        )

        if (
            "review_resume_selector" not in st.session_state
            or st.session_state["review_resume_selector"] not in resume_options
            or (
                saved_resume_id
                and str(resume_options.get(
                    st.session_state["review_resume_selector"]
                )) != str(saved_resume_id)
            )
        ):
            st.session_state["review_resume_selector"] = default_resume_name

        selected_resume_name = st.selectbox(
            "Select Resume",
            options=list(resume_options.keys()),
            key="review_resume_selector"
        )

        selected_resume_id = resume_options[selected_resume_name]

        st.markdown("---")

        render_review_history(selected_resume_id)

    except Exception as e:
        st.error(f"Unable to load review history: {e}")
