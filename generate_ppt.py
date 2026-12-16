import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_slide_layout = prs.slide_layouts[6]

    # Color Palette - Executive Modern Navy & Indigo
    BG_DARK = RGBColor(11, 15, 25)         # #0B0F19
    CARD_BG = RGBColor(23, 29, 43)         # #171D2B
    ACCENT_VIOLET = RGBColor(139, 92, 246) # #8B5CF6
    ACCENT_CYAN = RGBColor(6, 182, 212)    # #06B6D4
    ACCENT_EMERALD = RGBColor(16, 185, 129)# #10B981
    ACCENT_ROSE = RGBColor(244, 63, 94)    # #F43F5E
    TEXT_WHITE = RGBColor(255, 255, 255)
    TEXT_MUTED = RGBColor(148, 163, 184)   # #94A3B8
    BORDER_COLOR = RGBColor(51, 65, 85)    # #334155

    def add_header(slide, title, category, slide_num):
        # Background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.color.rgb = BG_DARK

        # Top Accent Bar
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = ACCENT_VIOLET
        top_bar.line.color.rgb = ACCENT_VIOLET

        # Category Pill / Breadcrumb
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(8), Inches(0.4))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = f"QUIZGUARD™ ENTERPRISE • {category.upper()}"
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN
        p_cat.font.name = "Arial"

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(10.5), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.font.name = "Arial"

        # Slide Number Badge
        sn_box = slide.shapes.add_textbox(Inches(11.5), Inches(0.4), Inches(1.2), Inches(0.5))
        tf_sn = sn_box.text_frame
        p_sn = tf_sn.paragraphs[0]
        p_sn.text = f"SLIDE {slide_num:02d} / 10"
        p_sn.alignment = PP_ALIGN.RIGHT
        p_sn.font.size = Pt(10)
        p_sn.font.bold = True
        p_sn.font.color.rgb = ACCENT_VIOLET
        p_sn.font.name = "Arial"

    # ==========================================================
    # SLIDE 1: TITLE SLIDE (COMBINED REVIEW 1 & 2)
    # ==========================================================
    s1 = prs.slides.add_slide(blank_slide_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_DARK
    bg1.line.color.rgb = BG_DARK

    # Top gradient-like ribbon
    ribbon = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    ribbon.fill.solid()
    ribbon.fill.fore_color.rgb = ACCENT_VIOLET
    ribbon.line.color.rgb = ACCENT_VIOLET

    # Main Center Container
    c1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(0.8), Inches(10.933), Inches(5.9))
    c1.fill.solid()
    c1.fill.fore_color.rgb = CARD_BG
    c1.line.color.rgb = BORDER_COLOR

    t_box = s1.shapes.add_textbox(Inches(1.6), Inches(1.1), Inches(10.1), Inches(3.2))
    tf1 = t_box.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "TOTAL QUALITY MANAGEMENT (TQM) COURSE PROJECT"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_CYAN
    p0.space_after = Pt(10)

    p1 = tf1.add_paragraph()
    p1.text = "QuizGuard™ Enterprise: Online Quiz System"
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.space_after = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Automated Academic Assessment & Defect Prevention System"
    p2.font.size = Pt(18)
    p2.font.color.rgb = ACCENT_VIOLET
    p2.space_after = Pt(12)

    p3 = tf1.add_paragraph()
    p3.text = "Quality Goal: Q09 — Defect Density Reduction & Zero-Crash Fault Tolerance"
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = ACCENT_EMERALD

    # Metadata Grid in Slide 1
    meta_box = s1.shapes.add_textbox(Inches(1.6), Inches(4.3), Inches(10.1), Inches(2.0))
    tf_meta = meta_box.text_frame
    tf_meta.word_wrap = True

    p_m1 = tf_meta.paragraphs[0]
    p_m1.text = "PROJECT REVIEW STAGE: Combined Review 1 (Setup & SRS) + Review 2 (CRUD & Core Features)"
    p_m1.font.size = Pt(13)
    p_m1.font.bold = True
    p_m1.font.color.rgb = TEXT_WHITE
    p_m1.space_after = Pt(6)

    p_m2 = tf_meta.add_paragraph()
    p_m2.text = "Candidate Name: Khushi Kandpal   |   Student Roll No: 2410302029   |   Section: B.Tech CSE (Section B)"
    p_m2.font.size = Pt(12)
    p_m2.font.color.rgb = TEXT_MUTED
    p_m2.space_after = Pt(4)

    p_m3 = tf_meta.add_paragraph()
    p_m3.text = "Department: Computer Science & Engineering, Faculty of Technology   |   Date: October 2026"
    p_m3.font.size = Pt(11)
    p_m3.font.color.rgb = TEXT_MUTED

    # ==========================================================
    # SLIDE 2 (REVIEW 1): PROBLEM STATEMENT & QUALITY OBJECTIVE
    # ==========================================================
    s2 = prs.slides.add_slide(blank_slide_layout)
    add_header(s2, "Problem Statement & TQM Q09 Quality Goal", "Review 1 • Baseline & Objectives", 2)

    # Card 1: Problem Statement
    c2_1 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    c2_1.fill.solid()
    c2_1.fill.fore_color.rgb = CARD_BG
    c2_1.line.color.rgb = BORDER_COLOR

    t2_1 = s2.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf2_1 = t2_1.text_frame
    tf2_1.word_wrap = True

    h1 = tf2_1.paragraphs[0]
    h1.text = "1. The Industry Problem"
    h1.font.size = Pt(16)
    h1.font.bold = True
    h1.font.color.rgb = ACCENT_ROSE
    h1.space_after = Pt(10)

    bullets1 = [
        "High Defect Density in Exam Portals: Unhandled edge-case inputs cause unexpected HTTP 500 crashes during active examinations.",
        "Unsubmitted In-Flight Loss: Network disconnects or timer expirations frequently lead to lost candidate responses.",
        "Cheating & Order Bias: Static sequential questions facilitate candidate collaboration and compromise grading fairness.",
        "Absence of Real-Time Defect Telemetry: Institutional evaluators lack automated logging to trace defect recurrence and mean-time-between-failures (MTBF)."
    ]
    for b in bullets1:
        p = tf2_1.add_paragraph()
        p.text = f"•  {b}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    # Card 2: TQM Q09 Quality Goal
    c2_2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))
    c2_2.fill.solid()
    c2_2.fill.fore_color.rgb = CARD_BG
    c2_2.line.color.rgb = BORDER_COLOR

    t2_2 = s2.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf2_2 = t2_2.text_frame
    tf2_2.word_wrap = True

    h2 = tf2_2.paragraphs[0]
    h2.text = "2. TQM Quality Objective: Q09"
    h2.font.size = Pt(16)
    h2.font.bold = True
    h2.font.color.rgb = ACCENT_EMERALD
    h2.space_after = Pt(10)

    bullets2 = [
        "Defect Density Reduction: Eliminate fatal unhandled exceptions; benchmark reliability through automated regression testing.",
        "Zero-Crash Fault Isolation: Every DB query, form submission, and route is shielded by try-except-finally blocks with graceful user containment.",
        "Dual-Tier Defect Tracking: Handled anomalies committed synchronously to persistent SQLite system_bugs ledger AND appended to error.log.",
        "Six Sigma & Deming PDCA Alignment: Continuous cycle of error trapping, telemetry visualization, and schema consistency diagnostics."
    ]
    for b in bullets2:
        p = tf2_2.add_paragraph()
        p.text = f"•  {b}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    # ==========================================================
    # SLIDE 3 (REVIEW 1): SRS & PROJECT SCOPE
    # ==========================================================
    s3 = prs.slides.add_slide(blank_slide_layout)
    add_header(s3, "Software Requirements Specification (SRS) & Scope", "Review 1 • Specification", 3)

    # 3 Column Layout for Functional, Non-Functional, and Out-of-Scope
    cols = [
        ("Functional Requirements", ACCENT_CYAN, [
            "Role-Based Authentication: Strict isolation across Admin, Faculty, and Student roles.",
            "Dynamic Exam Allocation: Selective cohort assignment (ALL candidates vs. specific student).",
            "Fisher-Yates Shuffling: Non-deterministic question permutation per exam instance.",
            "Proctoring Telemetry: Real-time tab switch and window blur violation detection.",
            "Automated Evaluation: Instant grading with question-by-question rationale review."
        ]),
        ("Non-Functional Requirements", ACCENT_VIOLET, [
            "Reliability (Q09): Crash-free rate > 99.8% with zero unhandled 500 outages.",
            "Sub-Second Latency: In-memory evaluation and SQLite WAL mode response < 50ms.",
            "Input Sanitization: All inbound strings escaped against XSS injections.",
            "Light/Dark Theme: Zero-flicker theme engine with localStorage persistence.",
            "Audit Portability: Single-click CSV export of complete evaluation ledgers."
        ]),
        ("System Scope & Boundaries", ACCENT_EMERALD, [
            "Institutional Scope: Department of Computer Science & Engineering academic testing.",
            "Concurrency Boundary: Engineered for concurrent classroom cohorts (up to 300 candidates).",
            "Single Attempt Enforced: Configurable max attempts to block unauthorized retakes.",
            "Faculty Oversight: Full authority to reset candidate attempts and manage questions."
        ])
    ]

    for idx, (head, col_accent, items) in enumerate(cols):
        left_pos = Inches(0.8 + idx * 3.9)
        c = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(3.7), Inches(5.0))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR

        t = s3.shapes.add_textbox(left_pos + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.6))
        tf = t.text_frame
        tf.word_wrap = True

        h = tf.paragraphs[0]
        h.text = head
        h.font.size = Pt(14)
        h.font.bold = True
        h.font.color.rgb = col_accent
        h.space_after = Pt(10)

        for itm in items:
            p = tf.add_paragraph()
            p.text = f"• {itm}"
            p.font.size = Pt(10.5)
            p.font.color.rgb = TEXT_WHITE
            p.space_after = Pt(8)

    # ==========================================================
    # SLIDE 4 (REVIEW 1): USER ROLES & CLEARANCE HIERARCHY
    # ==========================================================
    s4 = prs.slides.add_slide(blank_slide_layout)
    add_header(s4, "Institutional User Roles & Security Clearance", "Review 1 • User Hierarchy", 4)

    roles = [
        ("1. Quality Assurance Administrator", ACCENT_VIOLET, "Executive Level", [
            "Executive Command Matrix: Live telemetry indicators (Crash-Free %, Active Faults, Question Bank Size).",
            "Centralized Bug Tracker: Inspects real-time exception logs with severity badges (Critical, High, Medium, Low).",
            "Master Audit Ledger: Global filterable submission registry with complete student attempt records.",
            "Production Diagnostics: Schema consistency checks, foreign key validation, session purging, and audit verification.",
            "Audit Export: Instant CSV download for accreditation and university auditing."
        ]),
        ("2. Faculty / Assessment Instructor", ACCENT_CYAN, "Curriculum Level", [
            "Curriculum Assessment Creator: Configurable duration (1-180m), pass percentage (1-100%), and max attempts.",
            "Selective Cohort Allocation: Assign to ALL enrolled students or restrict to specific candidate profile.",
            "Question Pool Management: Full CRUD (Create, Read, Update, Delete) with real-time live preview.",
            "Performance Analytics: Cohort mean percentage, pass rate distributions, and answer sheet inspection.",
            "Attempt Reset Authorization: Single-click reset to sanction valid retakes."
        ]),
        ("3. Student / Candidate Cohort", ACCENT_EMERALD, "Examination Level", [
            "Selective Portal View: Displays only examinations authorized for the student's roll number.",
            "Secure Focus Terminal: Live circular SVG countdown timer, distraction-free examination view.",
            "Anti-Cheating Environment: Fisher-Yates question sequence randomization and double-submission lock.",
            "Proctoring Focus Monitor: Automated detection and audit logging of tab switches and window blur.",
            "Analytical Scorecard: Question-by-question rationale review with chosen vs. verified answer breakdown."
        ])
    ]

    for idx, (title, color_tag, badge, points) in enumerate(roles):
        left_pos = Inches(0.8 + idx * 3.9)
        c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(3.7), Inches(5.0))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR

        t = s4.shapes.add_textbox(left_pos + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.6))
        tf = t.text_frame
        tf.word_wrap = True

        h = tf.paragraphs[0]
        h.text = title
        h.font.size = Pt(13)
        h.font.bold = True
        h.font.color.rgb = color_tag

        sub = tf.add_paragraph()
        sub.text = f"Clearance: {badge}"
        sub.font.size = Pt(9.5)
        sub.font.color.rgb = TEXT_MUTED
        sub.space_after = Pt(8)

        for pt in points:
            p = tf.add_paragraph()
            p.text = f"▸ {pt}"
            p.font.size = Pt(10)
            p.font.color.rgb = TEXT_WHITE
            p.space_after = Pt(6)

    # ==========================================================
    # SLIDE 5 (REVIEW 1): SYSTEM ARCHITECTURE & DATABASE DESIGN
    # ==========================================================
    s5 = prs.slides.add_slide(blank_slide_layout)
    add_header(s5, "Modular Folder Architecture & Database Schema", "Review 1 • System Design", 5)

    # Left: Folder Architecture
    c5_1 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    c5_1.fill.solid()
    c5_1.fill.fore_color.rgb = CARD_BG
    c5_1.line.color.rgb = BORDER_COLOR

    t5_1 = s5.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf5_1 = t5_1.text_frame
    tf5_1.word_wrap = True

    h5_1 = tf5_1.paragraphs[0]
    h5_1.text = "Modular Architecture & Technology Stack"
    h5_1.font.size = Pt(15)
    h5_1.font.bold = True
    h5_1.font.color.rgb = ACCENT_CYAN
    h5_1.space_after = Pt(8)

    arch_bullets = [
        "Backend Engine: Python 3.14 + Flask 3.1 (RESTful routes, decorators, Werkzeug security).",
        "Database Layer: SQLite 3 with WAL Mode and enforced Foreign Key constraints (PRAGMA foreign_keys = ON).",
        "Frontend Presentation: Semantic Jinja2 templates + Tailwind CSS CDN (Dual Light/Dark Mode) + FontAwesome 6.",
        "Modular Directory Structure:",
        "    app.py  -->  Core application controllers, telemetry engine & seeding",
        "    test_quiz.py  -->  Pytest regression test suite (11 unit/integration tests)",
        "    quiz_tqm.db  -->  Persistent normalized institutional database",
        "    error.log  -->  Tier-1 fault persistence stream",
        "    templates/  -->  Responsive templates (base, login, dashboards, take, review)"
    ]
    for b in arch_bullets:
        p = tf5_1.add_paragraph()
        p.text = b
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(4)

    # Right: Relational Database Schema
    c5_2 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))
    c5_2.fill.solid()
    c5_2.fill.fore_color.rgb = CARD_BG
    c5_2.line.color.rgb = BORDER_COLOR

    t5_2 = s5.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf5_2 = t5_2.text_frame
    tf5_2.word_wrap = True

    h5_2 = tf5_2.paragraphs[0]
    h5_2.text = "Normalized Relational Database Schema"
    h5_2.font.size = Pt(15)
    h5_2.font.bold = True
    h5_2.font.color.rgb = ACCENT_EMERALD
    h5_2.space_after = Pt(8)

    db_tables = [
        "users: id, username [UNIQUE], password_hash, role [CHECK], full_name, department, cohort, created_at.",
        "quizzes: id, course_code, title, description, duration_minutes, pass_percentage, max_attempts, target_student, created_by [FK -> users].",
        "questions: id, quiz_id [FK -> quizzes ON DELETE CASCADE], question_text, option_a, option_b, option_c, option_d, correct_option [CHECK: A,B,C,D], explanation.",
        "quiz_attempts: id, quiz_id [FK], student_id [FK], score, total_questions, percentage, status [CHECK: PASS, FAIL], time_taken_seconds, tab_switch_count, user_answers_json, submitted_at.",
        "system_bugs (Q09): id, bug_code, timestamp, severity [CHECK: CRITICAL, HIGH, MEDIUM, LOW], error_category, description, stack_trace, fallback_action, resolved."
    ]
    for t_desc in db_tables:
        p = tf5_2.add_paragraph()
        p.text = f"• {t_desc}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(6)

    # ==========================================================
    # SLIDE 6 (REVIEW 2): FULL CRUD IMPLEMENTATION
    # ==========================================================
    s6 = prs.slides.add_slide(blank_slide_layout)
    add_header(s6, "Complete CRUD Operations & Working Implementation", "Review 2 • CRUD Engine", 6)

    crud_items = [
        ("Assessment CRUD (Faculty Portal)", ACCENT_CYAN, [
            "CREATE: Assessment Creator with Course Code, Duration (1-180m), Pass Mark (1-100%), Max Attempts, and Target Cohort.",
            "READ: Kanban-style Assessment Catalog with real-time attempt counts, pass marks, and student allocations.",
            "UPDATE: Edit assessment configuration parameters and syllabus guidelines dynamically.",
            "DELETE: Safe cascading purge removing assessment and all associated question items and submissions."
        ]),
        ("Question Bank Full CRUD with Live Preview", ACCENT_VIOLET, [
            "CREATE (/questions/add): Strict server validation rejecting empty questions, non-distinct options, or invalid choices.",
            "READ (/questions): Question pool viewer displaying all registered items with correct answer keys.",
            "UPDATE (/questions/edit/<id>): Newly integrated edit capability allowing instructors to correct prompts without recreation.",
            "DELETE (/question/<id>/delete): Granular removal of individual assessment items."
        ]),
        ("Attempt Management & Reset CRUD", ACCENT_EMERALD, [
            "SUBMIT (/quiz/submit): Evaluates responses, computes score and percentage, and commits complete JSON answers map.",
            "SCORECARD (/attempt/<id>/review): Question-by-question review highlighting chosen vs. correct answers with rationales.",
            "AUDIT RESET (/attempt/<id>/reset): Authorizes faculty to clear an attempt to grant a sanctioned retake.",
            "DIAGNOSTIC PURGE (/diagnostics/purge-sessions): Administrator session maintenance."
        ])
    ]

    for idx, (title, color_tag, points) in enumerate(crud_items):
        left_pos = Inches(0.8 + idx * 3.9)
        c = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(3.7), Inches(5.0))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR

        t = s6.shapes.add_textbox(left_pos + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.6))
        tf = t.text_frame
        tf.word_wrap = True

        h = tf.paragraphs[0]
        h.text = title
        h.font.size = Pt(13)
        h.font.bold = True
        h.font.color.rgb = color_tag
        h.space_after = Pt(10)

        for pt in points:
            p = tf.add_paragraph()
            p.text = f"▸ {pt}"
            p.font.size = Pt(10)
            p.font.color.rgb = TEXT_WHITE
            p.space_after = Pt(8)

    # ==========================================================
    # SLIDE 7 (REVIEW 2): DUAL-TIER FAULT LOGGING (TQM Q09)
    # ==========================================================
    s7 = prs.slides.add_slide(blank_slide_layout)
    add_header(s7, "TQM Q09 Dual-Tier Fault Engine & Zero-Crash Architecture", "Review 2 • Reliability Engine", 7)

    # Left: Dual-Tier Architecture Card
    c7_1 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    c7_1.fill.solid()
    c7_1.fill.fore_color.rgb = CARD_BG
    c7_1.line.color.rgb = BORDER_COLOR

    t7_1 = s7.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf7_1 = t7_1.text_frame
    tf7_1.word_wrap = True

    h7_1 = tf7_1.paragraphs[0]
    h7_1.text = "Dual-Tier Fault Logging Architecture"
    h7_1.font.size = Pt(15)
    h7_1.font.bold = True
    h7_1.font.color.rgb = ACCENT_EMERALD
    h7_1.space_after = Pt(8)

    dt_bullets = [
        "Tier 1: Synchronous Append to Persistent 'error.log':",
        "  • Structured log format with timestamp, severity, error category, incident description, and sanitized stack trace.",
        "Tier 2: Real-time Persistence to SQLite 'system_bugs':",
        "  • Dedicated isolated DB connection with timeout locks to ensure commit even if userland transaction aborts.",
        "  • Unique tracking ID generated for every defect (e.g. DEF-4819).",
        "Zero-Crash User Guarantee:",
        "  • Unhandled runtime traps intercepted by @app.errorhandler(500), safely redirecting users with incident tracking reference codes instead of white-screen crashes.",
        "Audit Trail: Admin portal displays active vs. resolved faults with single-click resolution."
    ]
    for b in dt_bullets:
        p = tf7_1.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(4)

    # Right: Real Telemetry Code & Schema Diagnostics
    c7_2 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))
    c7_2.fill.solid()
    c7_2.fill.fore_color.rgb = CARD_BG
    c7_2.line.color.rgb = BORDER_COLOR

    t7_2 = s7.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf7_2 = t7_2.text_frame
    tf7_2.word_wrap = True

    h7_2 = tf7_2.paragraphs[0]
    h7_2.text = "Production Diagnostics & Metric Computation"
    h7_2.font.size = Pt(15)
    h7_2.font.bold = True
    h7_2.font.color.rgb = ACCENT_CYAN
    h7_2.space_after = Pt(8)

    diag_bullets = [
        "System Reliability Gauge Formula:",
        "  Reliability % = [ (Total System Operations - Critical Crashes) / Total Operations ] * 100",
        "  Currently benchmarked at 99.8%+ crash-free uptime.",
        "Production Diagnostics Suite:",
        "  1. Schema Consistency: Executes PRAGMA integrity_check to audit table stability.",
        "  2. Foreign Key Check: Executes PRAGMA foreign_key_check to verify referential integrity.",
        "  3. Session Purge: Eliminates stale proctoring tokens and temporary buffers.",
        "  4. Fault Simulation Trap: Controlled injection sandbox demonstrating live error containment for TQM evaluators."
    ]
    for b in diag_bullets:
        p = tf7_2.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(4)

    # ==========================================================
    # SLIDE 8 (REVIEW 2): EXAMINATION INTEGRITY & ANTI-CHEATING
    # ==========================================================
    s8 = prs.slides.add_slide(blank_slide_layout)
    add_header(s8, "Examination Integrity & Anti-Cheating Architecture", "Review 2 • Proctoring Engine", 8)

    integrity_modules = [
        ("1. Fisher-Yates Shuffling", ACCENT_CYAN, [
            "Knuth O(n) unbiased randomization algorithm.",
            "Ensures Student A and Student B receive distinct question sequences.",
            "Eliminates sequential collusion and neighbor-peeking during exams.",
            "Permutations generated per exam session with multiset integrity."
        ]),
        ("2. Circular SVG Countdown Timer", ACCENT_VIOLET, [
            "Synchronized countdown based on true elapsed server start time.",
            "Dynamic color transitions: Cyan (>2m) -> Warning Amber (<2m) -> Pulsing Crimson (<60s).",
            "Automated Submission Trigger: Zero unsubmitted drops on 00:00 timeout.",
            "Prevents time manipulation via client-side inspect tools."
        ]),
        ("3. Focus-Loss Proctoring Shield", ACCENT_ROSE, [
            "Listens to document.visibilitychange and window.blur events.",
            "Detects browser tab switches and multi-window split screening.",
            "Displays real-time warning modal to candidate.",
            "Stamps total violation flags into quiz_attempts audit ledger."
        ]),
        ("4. Anti-Tamper & Retake Controls", ACCENT_EMERALD, [
            "Unique submission_token per session blocks rapid double-clicking.",
            "Re-attempt restriction enforces max_attempts limit (default: 1).",
            "Back navigation and history pushState disabled during live test.",
            "Instructor attempt reset capability for sanctioned retakes."
        ])
    ]

    for idx, (title, color_tag, points) in enumerate(integrity_modules):
        left_pos = Inches(0.8 + idx * 2.95)
        c = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(2.8), Inches(5.0))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR

        t = s8.shapes.add_textbox(left_pos + Inches(0.15), Inches(2.0), Inches(2.5), Inches(4.6))
        tf = t.text_frame
        tf.word_wrap = True

        h = tf.paragraphs[0]
        h.text = title
        h.font.size = Pt(12)
        h.font.bold = True
        h.font.color.rgb = color_tag
        h.space_after = Pt(8)

        for pt in points:
            p = tf.add_paragraph()
            p.text = f"• {pt}"
            p.font.size = Pt(9.5)
            p.font.color.rgb = TEXT_WHITE
            p.space_after = Pt(6)

    # ==========================================================
    # SLIDE 9 (REVIEW 2): TEST SUITE & VERIFICATION (PYTEST)
    # ==========================================================
    s9 = prs.slides.add_slide(blank_slide_layout)
    add_header(s9, "Verification & Automated Pytest Test Suite (11/11)", "Review 2 • Quality Verification", 9)

    c9_1 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    c9_1.fill.solid()
    c9_1.fill.fore_color.rgb = CARD_BG
    c9_1.line.color.rgb = BORDER_COLOR

    t9_1 = s9.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf9_1 = t9_1.text_frame
    tf9_1.word_wrap = True

    h9_1 = tf9_1.paragraphs[0]
    h9_1.text = "Automated Test Suite (test_quiz.py)"
    h9_1.font.size = Pt(15)
    h9_1.font.bold = True
    h9_1.font.color.rgb = ACCENT_EMERALD
    h9_1.space_after = Pt(8)

    test_cases = [
        "Test 1: Index availability and login redirect (HTTP 200/302).",
        "Test 2: Strict server-side boundary validation (null inputs, short usernames, invalid durations, duplicate options).",
        "Test 3: Unauthorized route isolation (HTTP 403 trapping for student privilege escalation attempts).",
        "Test 4: Fisher-Yates randomization difference and multiset integrity.",
        "Test 5: Pass/Fail boundary calculations (50% threshold, 49.9% FAIL, 100% PASS, 0% FAIL).",
        "Test 6: Double submission and forged token protection."
    ]
    for tc in test_cases:
        p = tf9_1.add_paragraph()
        p.text = f"✓  {tc}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(5)

    c9_2 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))
    c9_2.fill.solid()
    c9_2.fill.fore_color.rgb = CARD_BG
    c9_2.line.color.rgb = BORDER_COLOR

    t9_2 = s9.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf9_2 = t9_2.text_frame
    tf9_2.word_wrap = True

    h9_2 = tf9_2.paragraphs[0]
    h9_2.text = "Integration Tests & Execution Evidence"
    h9_2.font.size = Pt(15)
    h9_2.font.bold = True
    h9_2.font.color.rgb = ACCENT_CYAN
    h9_2.space_after = Pt(8)

    test_cases2 = [
        "Test 7: Dual-tier fault logging persistence (SQLite system_bugs commit + error.log file append).",
        "Test 8: Admin CSV export header and MIME type verification.",
        "Test 9: Selective target cohort allocation isolation.",
        "Test 10: Question Full CRUD (Question update/edit endpoint).",
        "Test 11: Production schema & foreign key diagnostic execution.",
        "Execution Summary: 11 passed in 10.20s (100% pass rate).",
        "Regression Shield: Zero runtime regressions across builds."
    ]
    for tc in test_cases2:
        p = tf9_2.add_paragraph()
        p.text = f"✓  {tc}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(5)

    # ==========================================================
    # SLIDE 10: DEMONSTRATION & REVIEW CONCLUSION
    # ==========================================================
    s10 = prs.slides.add_slide(blank_slide_layout)
    add_header(s10, "Working Demonstration & Project Deliverables", "Conclusion • Live Evidence", 10)

    c10_1 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    c10_1.fill.solid()
    c10_1.fill.fore_color.rgb = CARD_BG
    c10_1.line.color.rgb = BORDER_COLOR

    t10_1 = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf10_1 = t10_1.text_frame
    tf10_1.word_wrap = True

    h10_1 = tf10_1.paragraphs[0]
    h10_1.text = "Curriculum Data & Working Demo"
    h10_1.font.size = Pt(15)
    h10_1.font.bold = True
    h10_1.font.color.rgb = ACCENT_VIOLET
    h10_1.space_after = Pt(8)

    demo_bullets = [
        "Pre-Seeded Authentic Academic Cohorts:",
        "  • Faculty: Dr. Rajesh Sharma (Head QA), Er. Anita Kapoor",
        "  • Candidates: Khushi Kandpal (2410302029), Aadarsh Bharti, Amit Suyal",
        "Active Curriculum Assessments:",
        "  1. CSE-TQM-401: TQM & Software Quality Assurance (10m, 50% pass mark, 5 realistic questions covering PDCA, Pareto, Ishikawa, Six Sigma).",
        "  2. CSE-OOP-302: Advanced Object-Oriented Architecture (15m, 60% pass mark, 3 realistic questions covering try-finally, SOLID LSP, ACID transactions).",
        "Production Ready: WSGI Gunicorn deployment support."
    ]
    for b in demo_bullets:
        p = tf10_1.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(4)

    c10_2 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))
    c10_2.fill.solid()
    c10_2.fill.fore_color.rgb = CARD_BG
    c10_2.line.color.rgb = BORDER_COLOR

    t10_2 = s10.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.6))
    tf10_2 = t10_2.text_frame
    tf10_2.word_wrap = True

    h10_2 = tf10_2.paragraphs[0]
    h10_2.text = "TQM Q09 Milestones & Compliance"
    h10_2.font.size = Pt(15)
    h10_2.font.bold = True
    h10_2.font.color.rgb = ACCENT_EMERALD
    h10_2.space_after = Pt(8)

    summary_bullets = [
        "Review 1 Setup & SRS: 100% Complete",
        "  • Clear problem statement, normalized ER design, modular architecture, and formal user clearance.",
        "Review 2 CRUD & Core Features: 100% Complete",
        "  • Full Assessment & Question Bank CRUD (Create, Read, Update, Delete) with live preview.",
        "  • Anti-cheating Fisher-Yates, tab switch detection, circular SVG timer, and attempt limits.",
        "  • Dual-tier SQLite + error.log telemetry with 99.8%+ crash-free uptime.",
        "Repository Deliverables:",
        "  app.py, test_quiz.py, requirements.txt, quiz_tqm.db, error.log, and 10 Jinja2 templates."
    ]
    for b in summary_bullets:
        p = tf10_2.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(4)

    output_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "QuizGuard_TQM_Review1_Review2.pptx")
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_deck()
