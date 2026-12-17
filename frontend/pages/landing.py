import streamlit as st
import textwrap


def render_html(content):
    st.html(textwrap.dedent(content))


def show_landing_page():


    def render_html(content):
        st.html(textwrap.dedent(content))

    render_html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    :root {
        --primary: #635BFF;
        --dark: #172554;
        --text: #475467;
        --muted: #8490A5;
        --border: #E8EAF2;
        --background: #F8F9FD;
    }

    html {
        scroll-behavior: smooth;
    }

    .stApp {
        background: #FBFCFF;
        color: var(--dark);
        font-family: 'DM Sans', sans-serif;
    }

    * {
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        max-width: 1250px;
        padding: 1.5rem 2rem 0 2rem;
    }

    /* NAVBAR */

    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0 23px;
        border-bottom: 1px solid var(--border);
    }

    .brand {
        font-size: 29px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: var(--dark);
    }

    .brand span {
        color: var(--primary);
    }

    .nav-links {
        display: flex;
        align-items: center;
        gap: 38px;
    }

    .nav-links a {
        color: #586174;
        font-size: 15px;
        font-weight: 600;
        text-decoration: none;
    }

    .nav-links a:hover {
        color: var(--primary);
    }

    /* HERO */

    .hero {
        text-align: center;
        padding: 105px 0 65px;
    }

    .eyebrow {
        display: inline-block;
        background: #F0EEFF;
        color: #6258E8;
        padding: 10px 19px;
        border-radius: 30px;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 27px;
        letter-spacing: .3px;
    }

    .hero h1 {
        max-width: 950px;
        margin: 0 auto;
        color: var(--dark);
        font-size: 64px;
        font-weight: 800;
        letter-spacing: -3px;
        line-height: 1.13;
    }

    .hero h1 span {
        color: var(--primary);
    }

    .hero-description {
        max-width: 690px;
        margin: 24px auto 0;
        color: #69758B;
        font-size: 18px;
        line-height: 1.8;
    }

    .hero-note {
        color: #929BAD;
        font-size: 12px;
        text-align: center;
        margin-top: 17px;
    }

    /* BUTTONS */

    div.stButton > button {
        min-height: 48px;
        border-radius: 10px;
        font-size: 15px;
        font-weight: 700;
        transition: .2s ease;
    }

    div.stButton > button[kind="primary"] {
        background: var(--primary);
        color: white;
        border: 1px solid var(--primary);
    }

    div.stButton > button[kind="primary"]:hover {
        background: #5148E5;
        border-color: #5148E5;
        transform: translateY(-2px);
    }

    div.stButton > button[kind="secondary"] {
        color: var(--dark);
        border: 1px solid #DDE1EB;
        background: white;
    }


    /* PRODUCT PREVIEW */

    .preview-wrapper {
        margin: 65px auto 100px;
        max-width: 1050px;
        padding: 0 5px;
    }

    .preview-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        margin-bottom: 20px;
    }

    .preview-heading {
        font-size: 20px;
        font-weight: 800;
        color: var(--dark);
        letter-spacing: -.5px;
    }

    .preview-label {
        font-size: 11px;
        font-weight: 700;
        color: #635BFF;
        background: #F0EEFF;
        padding: 8px 13px;
        border-radius: 20px;
        letter-spacing: .4px;
    }

    /* MAIN REVIEW CARD */

    .review-card {
        background: #FFFFFF;
        border: 1px solid #E6E8F0;
        border-radius: 20px;
        padding: 32px;
        box-shadow: 0 16px 50px rgba(29, 41, 76, .055);
    }

    /* REVIEW HEADER */

    .review-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 15px;
        padding-bottom: 25px;
        border-bottom: 1px solid #EAECF2;
    }

    .review-top h3 {
        font-size: 21px;
        font-weight: 800;
        margin: 0;
        color: #172554;
        letter-spacing: -.5px;
    }

    .review-top p {
        font-size: 13px;
        color: #8490A5;
        margin: 7px 0 0;
    }

    .completed {
        background: #EAF8F0;
        color: #168653;
        padding: 8px 14px;
        border-radius: 30px;
        font-size: 11px;
        font-weight: 700;
    }

    /* OVERALL SCORE */

    .overall {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 20px;
        background: linear-gradient(110deg, #F5F4FF, #F9F8FF);
        border: 1px solid #E9E6FF;
        border-radius: 15px;
        padding: 25px;
        margin: 25px 0;
    }

    .overall-label {
        font-size: 13px;
        color: #6C718A;
        font-weight: 600;
    }

    .overall-score {
        font-size: 46px;
        font-weight: 800;
        color: #635BFF;
        letter-spacing: -2px;
        margin-top: 5px;
    }

    .overall-score small {
        font-size: 16px;
        color: #929BAD;
        font-weight: 600;
        letter-spacing: 0;
    }

    /* INDIVIDUAL REVIEW SECTIONS */

    .review-section {
        background: #FFFFFF;
        border: 1px solid #E8EAF2;
        border-radius: 14px;
        padding: 23px;
        margin-top: 16px;
        transition: border-color .2s ease, box-shadow .2s ease;
    }

    .review-section:hover {
        border-color: #D4D0FF;
        box-shadow: 0 5px 18px rgba(29, 41, 76, .035);
    }

    .section-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 13px;
    }

    .section-heading h4 {
        margin: 0;
        font-size: 16px;
        color: #172554;
        font-weight: 800;
    }

    .section-score {
        font-size: 12px;
        font-weight: 800;
        color: #635BFF;
        background: #F0EEFF;
        padding: 7px 12px;
        border-radius: 20px;
    }

    .score-track {
        width: 100%;
        height: 8px;
        background: #EDF0F5;
        border-radius: 10px;
        overflow: hidden;
        margin-bottom: 15px;
    }

    .score-fill {
        height: 100%;
        background: linear-gradient(90deg, #8178FF, #635BFF);
        border-radius: 10px;
    }

    .section-description {
        color: #667085;
        font-size: 13px;
        line-height: 1.85;
        margin: 0;
    }

    .suggestion-title {
        font-size: 12px;
        font-weight: 800;
        color: #344054;
        margin: 18px 0 9px;
    }

    .suggestion-list {
        padding-left: 20px;
        margin: 0;
    }

    .suggestion-list li {
        color: #667085;
        font-size: 12px;
        line-height: 2;
    }

    /* STRENGTHS AND IMPROVEMENTS */

    .insight-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 16px;
        margin-top: 17px;
    }

    .insight-card {
        border: 1px solid #E8EAF2;
        border-radius: 14px;
        padding: 23px;
        background: #FFFFFF;
    }

    .insight-card h4 {
        font-size: 15px;
        color: #172554;
        font-weight: 800;
        margin: 0 0 14px;
    }

    .insight-card ul {
        padding-left: 19px;
        margin: 0;
    }

    .insight-card li {
        font-size: 12px;
        line-height: 2;
        color: #667085;
    }

    /* MISSING SKILLS */

    .missing-skills {
        display: flex;
        gap: 9px;
        flex-wrap: wrap;
        margin-top: 15px;
    }

    .skill-tag {
        font-size: 11px;
        font-weight: 700;
        color: #635BFF;
        background: #F0EEFF;
        border: 1px solid #E6E2FF;
        padding: 8px 12px;
        border-radius: 8px;
    }

    /* RESPONSIVE PREVIEW */

    @media (max-width: 768px) {
        .preview-wrapper {
            margin: 45px auto 65px;
        }

        .review-card {
            padding: 17px;
            border-radius: 15px;
        }

        .review-top h3 {
            font-size: 18px;
        }

        .overall {
            padding: 19px;
        }

        .overall-score {
            font-size: 39px;
        }

        .review-section,
        .insight-card {
            padding: 17px;
        }

        .insight-grid {
            grid-template-columns: 1fr;
        }

        .preview-heading {
            font-size: 17px;
        }
    }


    .skill-tag {
        font-size: 11px;
        font-weight: 700;
        color: #635BFF;
        background: #F0EEFF;
        padding: 7px 11px;
        border-radius: 7px;
    }

    /* GENERAL SECTIONS */

    .section {
        padding: 75px 0 35px;
        scroll-margin-top: 30px;
    }

    .section-heading-main {
        text-align: center;
        margin-bottom: 43px;
    }

    .section-heading-main h2 {
        font-size: 39px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: var(--dark);
        margin: 0;
    }

    .section-heading-main p {
        font-size: 16px;
        color: #7A8599;
        margin-top: 13px;
        line-height: 1.7;
    }

    /* FEATURE CARDS */

    .feature-card {
        height: 100%;
        min-height: 210px;
        background: white;
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 25px;
        transition: .2s ease;
        margin-bottom: 17px;
    }

    .feature-card:hover {
        border-color: #C8C4FF;
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(29,41,76,.05);
    }

    .feature-icon {
        width: 45px;
        height: 45px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #F0EEFF;
        border-radius: 12px;
        font-size: 21px;
        margin-bottom: 19px;
    }

    .feature-card h3 {
        color: var(--dark);
        font-size: 17px;
        font-weight: 800;
        margin: 0 0 10px;
    }

    .feature-card p {
        color: #7A8599;
        font-size: 13px;
        line-height: 1.8;
        margin: 0;
    }

    /* HOW IT WORKS */

    .step-card {
        height: 100%;
        min-height: 185px;
        border: 1px solid var(--border);
        border-radius: 14px;
        background: white;
        padding: 25px;
        margin-bottom: 15px;
    }

    .step-number {
        color: var(--primary);
        font-size: 13px;
        font-weight: 800;
    }

    .step-card h3 {
        font-size: 17px;
        font-weight: 800;
        color: var(--dark);
        margin: 17px 0 9px;
    }

    .step-card p {
        font-size: 13px;
        line-height: 1.8;
        color: #7A8599;
    }

    /* CTA */

    .cta {
        background: linear-gradient(120deg, #172554, #35308C);
        border-radius: 20px;
        padding: 65px 25px;
        text-align: center;
        margin: 90px 0 55px;
        scroll-margin-top: 30px;
    }

    .cta h2 {
        color: white;
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1px;
        margin: 0;
    }

    .cta p {
        color: #D1D5E7;
        font-size: 15px;
        margin: 15px auto 0;
        max-width: 600px;
        line-height: 1.8;
    }

    /* FOOTER */

    .footer {
        border-top: 1px solid var(--border);
        padding: 30px 0;
        margin-top: 30px;
    }

    .footer-brand {
        font-size: 21px;
        font-weight: 800;
        color: var(--dark);
    }

    .footer-brand span {
        color: var(--primary);
    }

    .footer-text {
        color: #8992A5;
        font-size: 12px;
        line-height: 1.8;
        margin-top: 8px;
    }

    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero {
            padding: 65px 0 35px;
        }

        .hero h1 {
            font-size: 41px;
            letter-spacing: -1.8px;
        }

        .hero-description {
            font-size: 15px;
        }

        .nav-links {
            gap: 12px;
        }

        .nav-links a {
            font-size: 11px;
        }

        .brand {
            font-size: 22px;
        }

        .section-heading-main h2 {
            font-size: 29px;
        }

        .insight-grid {
            grid-template-columns: 1fr;
        }

        .cta h2 {
            font-size: 29px;
        }
    }
    
    @media (max-width: 640px) {
        .hero { padding: 24px 0 16px; }
        .hero h1 { font-size: clamp(30px, 9vw, 40px); letter-spacing: -1.2px; }
        .eyebrow { font-size: 11px; padding: 8px 14px; margin-bottom: 18px; }
        .preview-wrapper { margin: 32px auto 24px; }
        .section { padding: 36px 0 8px; }
        .section-heading-main { margin-bottom: 16px; }
        .feature-card, .step-card { min-height: 0; margin-bottom: 0; }
        .cta { padding: 40px 18px; margin: 48px 0 16px; }
        .section-description { font-size: 14px; }
        .suggestion-list li, .insight-card li { font-size: 13px; }
    }
    </style>
    """)


    # --------------------------------------------------
    # NAVBAR
    # --------------------------------------------------

    st.markdown(
        """
    <style>
    div[data-testid="stHorizontalBlock"]:has(.nav-row-marker) {
        align-items: center;
        padding: 8px 0 16px;
        border-bottom: 1px solid #E8EAF2;
        margin-bottom: 16px;
    }

    .landing-brand {
        font-size: 27px;
        font-weight: 800;
        letter-spacing: -1.3px;
        color: #172554;
        white-space: nowrap;
    }

    .landing-brand span {
        color: #635BFF;
    }

    .landing-links {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 36px;
    }

    .landing-links a {
        color: #586174;
        font-size: 14px;
        font-weight: 600;
        text-decoration: none;
        white-space: nowrap;
        transition: color 0.2s ease;
    }

    .landing-links a:hover {
        color: #635BFF;
    }

    @media (max-width: 900px) {
        div[data-testid="stHorizontalBlock"]:has(.nav-row-marker) {
            display: grid !important;
            grid-template-columns: 1fr 1fr;
            gap: 18px 10px !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.nav-row-marker) > div[data-testid="stColumn"] {
            width: 100% !important;
            min-width: 0 !important;
        }
        .landing-links {
            justify-content: flex-end;
            gap: 20px;
            padding-bottom: 14px;
        }
    }

    @media (max-width: 640px) {
        div[data-testid="stHorizontalBlock"]:has(.nav-row-marker) > div[data-testid="stColumn"]:nth-child(-n+2) {
            grid-column: 1 / -1;
        }
        .landing-brand { text-align: center; }
        .landing-links { justify-content: center; }
        .landing-links a { padding: 6px 0; }
    }

    </style>
    """,
        unsafe_allow_html=True,
    )

    col_brand, col_links, col_signin, col_signup = st.columns([2.2, 4.5, 1.3, 1.6], vertical_alignment="center")

    with col_brand:
        st.markdown(
            '<div class="nav-row-marker landing-brand">Resume<span>Lens</span></div>',
            unsafe_allow_html=True,
        )

    with col_links:
        st.markdown(
            """
    <div class="landing-links">
    <a href="#about">About</a>
    <a href="#features">Features</a>
    <a href="#how-it-works">How it works</a>
    </div>
    """,
            unsafe_allow_html=True,
        )

    with col_signin:
        if st.button(
            "Sign In",
            key="navbar_signin",
            type="secondary",
            use_container_width=True,
        ):
            st.session_state["page"] = "login"
            st.rerun()

    with col_signup:
        if st.button(
            "Get Started →",
            key="navbar_signup",
            type="primary",
            use_container_width=True,
        ):
            st.session_state["page"] = "signup"
            st.rerun()




    # --------------------------------------------------
    # HERO SECTION
    # --------------------------------------------------

    render_html("""
    <div class="hero">

        <div class="eyebrow">
            ✦ AI-POWERED RESUME INTELLIGENCE
        </div>

        <h1>
            Your Resume Deserves
            <span>More Than a Quick Look.</span>
        </h1>

        <p class="hero-description">
            Understand how your resume performs against your dream job.
            Get detailed AI-powered feedback, discover skill gaps,
            and learn exactly where you can improve.
        </p>

    </div>
    """)

    hero_col1, hero_col2, hero_col3 = st.columns([1, 1.5, 1])

    with hero_col2:
        if st.button(
            "Get Started  →",
            type="primary",
            use_container_width=True,
            key="hero_cta"
        ):
            st.session_state["page"] = "signup"
            st.rerun()


    render_html("""
    <div class="hero-note">
        Upload your resume · Choose your target role · Get actionable insights
    </div>
    """)


    # --------------------------------------------------
    # AI REVIEW PRODUCT PREVIEW
    # --------------------------------------------------

    render_html("""
    <div class="preview-wrapper">

        <div class="preview-header">
            <div class="preview-heading">A closer look at your AI review</div>
            <div class="preview-label">PRODUCT PREVIEW</div>
        </div>

        <div class="review-card">

            <div class="review-top">
                <div>
                    <h3>Resume Analysis</h3>
                    <p>Sample candidate · Target role: Python Developer</p>
                </div>

                <div class="completed">✓ Review completed</div>
            </div>

            <div class="overall">
                <div>
                    <div class="overall-label">Overall Resume Score</div>
                    <div class="overall-score">82 <small>/ 100</small></div>
                </div>
                <div>
                    <div class="overall-label">Your resume has a good foundation</div>
                </div>
            </div>

            <div class="review-section">
                <div class="section-heading">
                    <h4>AI Summary</h4>
                </div>
                <p class="section-description">
                    Your resume demonstrates a good foundation for a Python
                    Developer role. Your technical skills and projects are
                    relevant, but your experience descriptions could better
                    communicate measurable impact and alignment with the job
                    requirements.
                </p>
            </div>

            <div class="review-section">
                <div class="section-heading">
                    <h4>Technical Skills</h4>
                    <span class="section-score">85 / 100</span>
                </div>

                <div class="score-track">
                    <div class="score-fill" style="width:85%"></div>
                </div>

                <p class="section-description">
                    Your Python and FastAPI knowledge aligns well with
                    the technical requirements of this role.
                </p>

                <div class="suggestion-title">Improvement Suggestions</div>
                <ul class="suggestion-list">
                    <li>Highlight relevant database experience.</li>
                    <li>Include practical API development examples.</li>
                </ul>
            </div>

            <div class="review-section">
                <div class="section-heading">
                    <h4>Work Experience</h4>
                    <span class="section-score">65 / 100</span>
                </div>

                <div class="score-track">
                    <div class="score-fill" style="width:65%"></div>
                </div>

                <p class="section-description">
                    Your experience is relevant, but the descriptions
                    could better demonstrate your individual contribution.
                </p>

                <div class="suggestion-title">Improvement Suggestions</div>
                <ul class="suggestion-list">
                    <li>Add measurable achievements where possible.</li>
                    <li>Explain your contribution to each project.</li>
                </ul>
            </div>

            <div class="review-section">
                <div class="section-heading">
                    <h4>Projects</h4>
                    <span class="section-score">90 / 100</span>
                </div>

                <div class="score-track">
                    <div class="score-fill" style="width:90%"></div>
                </div>

                <p class="section-description">
                    Your projects demonstrate strong practical experience
                    and relevant technical implementation.
                </p>

                <div class="suggestion-title">Improvement Suggestions</div>
                <ul class="suggestion-list">
                    <li>Highlight the technical challenges you solved.</li>
                    <li>Include relevant project links.</li>
                </ul>
            </div>

            <div class="insight-grid">

                <div class="insight-card">
                    <h4>✦ Strengths</h4>
                    <ul>
                        <li>Relevant technical skills</li>
                        <li>Practical project experience</li>
                        <li>Good development foundation</li>
                    </ul>
                </div>

                <div class="insight-card">
                    <h4>↗ Areas to Improve</h4>
                    <ul>
                        <li>Measurable achievements</li>
                        <li>Job-specific keywords</li>
                        <li>Experience descriptions</li>
                    </ul>
                </div>

            </div>

            <div class="review-section">
                <div class="section-heading">
                    <h4>Missing Skills</h4>
                </div>

                <p class="section-description">
                    Consider developing these skills to strengthen
                    your alignment with the target role.
                </p>

                <div class="missing-skills">
                    <span class="skill-tag">Docker</span>
                    <span class="skill-tag">CI/CD</span>
                    <span class="skill-tag">Unit Testing</span>
                </div>
            </div>

        </div>
    </div>
    """)


    # --------------------------------------------------
    # FEATURES
    # --------------------------------------------------

    render_html("""
    <div class="section" id="features">
        <div class="section-heading-main">
            <h2>Everything You Need to Improve</h2>
            <p>
                Go beyond a basic resume check with detailed,
                job-specific AI insights.
            </p>
        </div>
    </div>
    """)

    features = [
        (
            "📊",
            "Resume Scoring",
            "Understand how your resume aligns with a particular job description."
        ),
        (
            "🎯",
            "Job-Specific Reviews",
            "Evaluate the same resume against multiple target roles and jobs."
        ),
        (
            "🔍",
            "Skill Gap Detection",
            "Discover missing skills and important keywords from job requirements."
        ),
        (
            "💡",
            "AI Improvement Suggestions",
            "Get practical feedback to make your resume more effective."
        ),
        (
            "📑",
            "Section-wise Feedback",
            "Understand the strengths and weaknesses of individual resume sections."
        ),
        (
            "📁",
            "Review History",
            "Keep your resumes and previous job-specific analyses organized."
        )
    ]

    for start in range(0, len(features), 3):
        columns = st.columns(3)

        for column, feature in zip(
            columns,
            features[start:start + 3]
        ):
            icon, title, description = feature

            with column:
                render_html(f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """)


    # --------------------------------------------------
    # HOW IT WORKS
    # --------------------------------------------------

    render_html("""
    <div class="section" id="how-it-works">

        <div class="section-heading-main">
            <h2>How ResumeLens Works</h2>
            <p>
                Three simple steps to get a better understanding
                of your resume.
            </p>
        </div>

    </div>
    """)

    steps = [
        (
            "01",
            "Upload Your Resume",
            "Upload your PDF resume securely to get started."
        ),
        (
            "02",
            "Choose Your Target Job",
            "Enter your target role and provide the job description."
        ),
        (
            "03",
            "Get AI Insights",
            "Explore detailed feedback, scores, skill gaps and suggestions."
        )
    ]

    columns = st.columns(3)

    for column, step in zip(columns, steps):
        number, title, description = step

        with column:
            render_html(f"""
            <div class="step-card">
                <div class="step-number">STEP {number}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """)


    # --------------------------------------------------
    # FINAL CTA
    # --------------------------------------------------

    render_html("""
    <div class="cta" id="get-started">
        <h2>Ready to Make Your Resume Stronger?</h2>

        <p>
            Get a deeper understanding of your resume,
            discover opportunities to improve, and take
            a more confident step towards your next role.
        </p>
    </div>
    """)

    cta1, cta2, cta3 = st.columns([1, 1.5, 1])

    with cta2:
        if st.button(
            "Start Your Resume Review  →",
            type="primary",
            use_container_width=True,
            key="bottom_cta"
        ):
            st.session_state["page"] = "signup"
            st.rerun()


    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    render_html("""
    <div class="footer">

        <div class="footer-brand">
            Resume<span>Lens</span>
        </div>

        <div class="footer-text">
            Smarter resume insights. Better career decisions.
            <br>
            © 2026 ResumeLens. All rights reserved.
        </div>

    </div>
    """)