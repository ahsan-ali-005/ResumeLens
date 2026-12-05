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
        margin: 65px auto 110px;
        max-width: 1050px;
    }

    .preview-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 17px;
    }

    .preview-heading {
        font-size: 19px;
        font-weight: 800;
        color: var(--dark);
    }

    .preview-label {
        font-size: 11px;
        font-weight: 700;
        color: #64748B;
        background: #EEF1F7;
        padding: 7px 12px;
        border-radius: 20px;
    }

    .review-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 17px;
        padding: 30px;
        box-shadow: 0 15px 45px rgba(29, 41, 76, .06);
        margin-bottom: 16px;
    }

    .review-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
        padding-bottom: 23px;
        border-bottom: 1px solid var(--border);
    }

    .review-top h3 {
        font-size: 20px;
        font-weight: 800;
        margin: 0;
        color: var(--dark);
    }

    .review-top p {
        font-size: 12px;
        color: var(--muted);
        margin: 6px 0 0;
    }

    .completed {
        background: #EAF8F0;
        color: #168653;
        padding: 7px 13px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
    }

    .overall {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 20px;
        background: #F6F5FF;
        border: 1px solid #EAE8FF;
        border-radius: 13px;
        padding: 22px;
        margin: 22px 0;
    }

    .overall-label {
        font-size: 13px;
        color: #6C718A;
        font-weight: 600;
    }

    .overall-score {
        font-size: 42px;
        font-weight: 800;
        color: var(--primary);
        letter-spacing: -2px;
    }

    .overall-score small {
        font-size: 16px;
        color: #8992A5;
        letter-spacing: 0;
    }

    .review-section {
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 21px;
        margin-top: 15px;
    }

    .section-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 12px;
    }

    .section-heading h4 {
        margin: 0;
        font-size: 16px;
        color: var(--dark);
        font-weight: 800;
    }

    .section-score {
        font-size: 13px;
        font-weight: 800;
        color: #6258E8;
        background: #F0EEFF;
        padding: 6px 11px;
        border-radius: 20px;
    }

    .score-track {
        width: 100%;
        height: 7px;
        background: #EDF0F5;
        border-radius: 10px;
        overflow: hidden;
        margin-bottom: 14px;
    }

    .score-fill {
        height: 100%;
        background: #635BFF;
        border-radius: 10px;
    }

    .section-description {
        color: #667085;
        font-size: 13px;
        line-height: 1.8;
        margin: 0;
    }

    .suggestion-title {
        font-size: 12px;
        font-weight: 800;
        color: #344054;
        margin: 16px 0 8px;
    }

    .suggestion-list {
        padding-left: 19px;
        margin: 0;
    }

    .suggestion-list li {
        color: #667085;
        font-size: 12px;
        line-height: 1.9;
    }

    .insight-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 15px;
        margin-top: 17px;
    }

    .insight-card {
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 20px;
        background: white;
    }

    .insight-card h4 {
        font-size: 15px;
        color: var(--dark);
        margin: 0 0 13px;
    }

    .insight-card ul {
        padding-left: 18px;
        margin: 0;
    }

    .insight-card li {
        font-size: 12px;
        line-height: 1.9;
        color: #667085;
    }

    .missing-skills {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
        margin-top: 13px;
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
    </style>
    """)


    # --------------------------------------------------
    # NAVBAR
    # --------------------------------------------------

    render_html("""
    <div class="navbar">
        <div class="brand">Resume<span>Lens</span></div>

        <div class="nav-links">
            <a href="#features">Features</a>
            <a href="#how-it-works">How it works</a>
            <a href="#get-started">Get started</a>
        </div>
    </div>
    """)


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