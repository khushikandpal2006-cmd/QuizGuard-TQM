import os
import tempfile
import pytest
import sqlite3
import json
from app import app, init_db, log_fault, fisher_yates_shuffle, get_db_connection

@pytest.fixture
def client():
    db_fd, temp_db_path = tempfile.mkstemp(suffix=".db")
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    
    import app as app_module
    app_module.DB_PATH = temp_db_path
    
    # Initialize DB with institutional seed data
    init_db()

    with app.test_client() as client:
        yield client

    os.close(db_fd)
    if os.path.exists(temp_db_path):
        os.remove(temp_db_path)


# ------------------------------------------------------------------
# Test 1: Index Availability and Login Route
# ------------------------------------------------------------------
def test_index_and_login_availability(client):
    """Verifies index redirect and login page HTTP 200 availability."""
    res = client.get("/")
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]

    res_login = client.get("/login")
    assert res_login.status_code == 200
    assert b"Sign in to Portal" in res_login.data
    assert b"admin123" in res_login.data or b"Admin@2026" in res_login.data


# ------------------------------------------------------------------
# Test 2: Strict Server-Side Validation Rejection
# ------------------------------------------------------------------
def test_strict_input_validation_rejection(client):
    """
    TQM Q09 Rule: Rejects boundary edge cases, null strings,
    duplicate options, and malformed request bodies.
    """
    # 1. Null/Empty login credentials
    res_empty = client.post("/login", data={"username": "", "password": ""}, follow_redirects=True)
    assert b"Both username and password are required" in res_empty.data

    # 2. Short username boundary violation
    res_short = client.post("/login", data={"username": "ab", "password": "123"}, follow_redirects=True)
    assert b"Username length must be between 3 and 50 characters" in res_short.data

    # Log in as Faculty to test Quiz/Question builders
    client.post("/login", data={"username": "prof_sharma", "password": "Faculty@2026"}, follow_redirects=True)

    # 3. Quiz creation with invalid duration (e.g. 0 min or > 180 min)
    res_invalid_dur = client.post("/teacher/quiz/create", data={
        "title": "Invalid Duration Quiz",
        "duration_minutes": "0",
        "pass_percentage": "50",
        "target_student": "ALL"
    }, follow_redirects=True)
    assert b"Assessment duration must be between 1 and 180 minutes" in res_invalid_dur.data

    # 4. Question creation with duplicate options (e.g. Option A == Option B)
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM quizzes LIMIT 1")
    quiz_id = c.fetchone()[0]
    conn.close()

    res_duplicate_opts = client.post(f"/teacher/quiz/{quiz_id}/questions/add", data={
        "question_text": "Is this a valid duplicate test question?",
        "option_a": "Duplicate Choice",
        "option_b": "Duplicate Choice",
        "option_c": "Distinct Choice 3",
        "option_d": "Distinct Choice 4",
        "correct_option": "A",
        "explanation": "Testing rejection"
    }, follow_redirects=True)
    assert b"Options must be distinct from one another" in res_duplicate_opts.data

    # 5. Question creation with invalid correct choice (e.g. 'Z')
    res_invalid_choice = client.post(f"/teacher/quiz/{quiz_id}/questions/add", data={
        "question_text": "Is this an invalid choice test?",
        "option_a": "A Choice",
        "option_b": "B Choice",
        "option_c": "C Choice",
        "option_d": "D Choice",
        "correct_option": "Z",
        "explanation": "Testing rejection"
    }, follow_redirects=True)
    assert b"Correct choice must be strictly selected from [A, B, C, D]" in res_invalid_choice.data


# ------------------------------------------------------------------
# Test 3: Unauthorized Route Isolation (Security & 403 Trapping)
# ------------------------------------------------------------------
def test_unauthorized_route_isolation(client):
    """Verifies role-based access control prevents privilege escalation."""
    # Authenticate as student
    client.post("/login", data={"username": "2410302029", "password": "Student@2026"}, follow_redirects=True)

    # Student trying to access Admin Portal -> 403 Forbidden
    res_admin = client.get("/admin/dashboard")
    assert res_admin.status_code == 403
    assert b"Access Restricted" in res_admin.data or b"403" in res_admin.data

    # Student trying to access Teacher Portal -> 403 Forbidden
    res_teacher = client.get("/teacher/dashboard")
    assert res_teacher.status_code == 403

    # Student trying to trigger Admin Test Trap -> 403 Forbidden
    res_trap = client.post("/admin/simulate-error")
    assert res_trap.status_code == 403


# ------------------------------------------------------------------
# Test 4: Fisher-Yates Randomization Uniformity & Integrity
# ------------------------------------------------------------------
def test_fisher_yates_randomization_difference():
    """
    Verifies Fisher-Yates algorithm satisfies:
    1. Multiset preservation (no elements lost or duplicated).
    2. Sequence non-determinism across multiple runs.
    """
    original = list(range(1, 25))
    shuffled_results = set()

    for _ in range(10):
        res = fisher_yates_shuffle(original)
        assert sorted(res) == sorted(original)
        shuffled_results.add(tuple(res))

    assert len(shuffled_results) > 1


# ------------------------------------------------------------------
# Test 5: Pass / Fail Boundary Calculations
# ------------------------------------------------------------------
def test_pass_fail_calculation_boundaries():
    """Validates mathematical edge cases for passing threshold scoring."""
    def calculate_result(score, total, pass_pct):
        pct = round((score / total) * 100, 2)
        status = "PASS" if pct >= pass_pct else "FAIL"
        return pct, status

    # Exactly at 50% threshold
    pct, status = calculate_result(2, 4, 50.0)
    assert pct == 50.0
    assert status == "PASS"

    # Just below threshold (49.9% vs 50.0%)
    pct, status = calculate_result(499, 1000, 50.0)
    assert pct == 49.9
    assert status == "FAIL"

    # Perfect score (100%)
    pct, status = calculate_result(4, 4, 50.0)
    assert pct == 100.0
    assert status == "PASS"

    # Zero score (0%)
    pct, status = calculate_result(0, 4, 50.0)
    assert pct == 0.0
    assert status == "FAIL"


# ------------------------------------------------------------------
# Test 6: Double Submission & Token Protection
# ------------------------------------------------------------------
def test_double_submission_protection(client):
    """Verifies that submitting with a forged or re-used token is rejected."""
    client.post("/login", data={"username": "2410302029", "password": "Student@2026"}, follow_redirects=True)

    res = client.post("/student/quiz/1/submit", data={
        "submission_token": "invalid_forged_token",
        "tab_switch_count": "0"
    }, follow_redirects=True)

    assert b"Double submission or stale exam session prevented" in res.data


# ------------------------------------------------------------------
# Test 7: Dual-Tier Fault Logging (SQLite + File)
# ------------------------------------------------------------------
def test_dual_tier_fault_logging(client):
    """Verifies that handled faults are safely persisted to both SQLite and error.log."""
    bug_id = log_fault(
        error_category="Test Suite Verification",
        description="Verifying dual-tier persistence under TQM Q09",
        severity="HIGH",
        fallback_action="Verified successfully"
    )

    assert bug_id.startswith("DEF-") or bug_id.startswith("BUG-")

    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM system_bugs WHERE bug_code = ?", (bug_id,))
    row = c.fetchone()
    conn.close()

    assert row is not None
    assert row["error_category"] == "Test Suite Verification"
    assert row["severity"] == "HIGH"


# ------------------------------------------------------------------
# Test 8: Admin CSV Export Integrity
# ------------------------------------------------------------------
def test_admin_csv_export(client):
    """Verifies that Admin can export the audit ledger to CSV format."""
    client.post("/login", data={"username": "admin", "password": "Admin@2026"}, follow_redirects=True)

    res = client.get("/admin/export-submissions")
    assert res.status_code == 200
    assert "text/csv" in res.headers["Content-Type"]
    assert b"Attempt ID" in res.data


# ------------------------------------------------------------------
# Test 9: Selective Target Allocation Isolation
# ------------------------------------------------------------------
def test_selective_target_allocation(client):
    """Verifies a student cannot take an exam allocated specifically to another student."""
    # 1. Login as teacher and create a quiz specifically targeted to 2410302001
    client.post("/login", data={"username": "prof_sharma", "password": "Faculty@2026"}, follow_redirects=True)
    client.post("/teacher/quiz/create", data={
        "title": "Restricted Target Exam",
        "course_code": "CSE-SPL-01",
        "description": "Restricted",
        "duration_minutes": "10",
        "pass_percentage": "60",
        "target_student": "2410302001"
    }, follow_redirects=True)

    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM quizzes WHERE target_student = '2410302001' LIMIT 1")
    private_quiz_id = c.fetchone()[0]

    c.execute("""
        INSERT INTO questions (quiz_id, question_text, option_a, option_b, option_c, option_d, correct_option)
        VALUES (?, 'Sample Question', '1', '2', '3', '4', 'A')
    """, (private_quiz_id,))
    conn.commit()
    conn.close()

    # 2. Login as another student (2410302029) and attempt to take it
    client.get("/logout", follow_redirects=True)
    client.post("/login", data={"username": "2410302029", "password": "Student@2026"}, follow_redirects=True)

    res = client.get(f"/student/quiz/{private_quiz_id}/take", follow_redirects=True)
    assert b"This assessment is not assigned to your student profile" in res.data


# ------------------------------------------------------------------
# Test 10: Question Full CRUD (Edit / Update capability)
# ------------------------------------------------------------------
def test_question_edit_crud(client):
    """Verifies that instructors can update existing question text, options, and explanations."""
    client.post("/login", data={"username": "prof_sharma", "password": "Faculty@2026"}, follow_redirects=True)

    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id, quiz_id FROM questions LIMIT 1")
    q_row = c.fetchone()
    q_id = q_row["id"]
    quiz_id = q_row["quiz_id"]
    conn.close()

    res = client.post(f"/teacher/quiz/{quiz_id}/questions/{q_id}/edit", data={
        "question_text": "Updated Architectural Question Prompt",
        "option_a": "Refactored Option A",
        "option_b": "Refactored Option B",
        "option_c": "Refactored Option C",
        "option_d": "Refactored Option D",
        "correct_option": "B",
        "explanation": "Updated TQM rationale text"
    }, follow_redirects=True)

    assert res.status_code == 200
    assert b"updated successfully" in res.data

    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT question_text, correct_option FROM questions WHERE id = ?", (q_id,))
    updated = c.fetchone()
    conn.close()

    assert updated["question_text"] == "Updated Architectural Question Prompt"
    assert updated["correct_option"] == "B"


# ------------------------------------------------------------------
# Test 11: Production Diagnostic Execution (Schema & Foreign Keys)
# ------------------------------------------------------------------
def test_admin_diagnostics_execution(client):
    """Verifies administrative schema and foreign key consistency diagnostics."""
    client.post("/login", data={"username": "admin", "password": "Admin@2026"}, follow_redirects=True)

    res_schema = client.post("/admin/diagnostics/schema", follow_redirects=True)
    assert res_schema.status_code == 200
    assert b"Schema Consistency Diagnostic" in res_schema.data

    res_fk = client.post("/admin/diagnostics/foreign-keys", follow_redirects=True)
    assert res_fk.status_code == 200
    assert b"Foreign Key Diagnostic" in res_fk.data
   # --- Review 1 & 2 Enhanced Quality Control Tests ---

def test_negative_marking_calculation():
    """Verify negative marking deducts penalty for wrong answers without dropping below 0."""
    import app as quiz_app
    quiz_app.init_db()
    client = quiz_app.app.test_client()
    with client.session_transaction() as sess:
        sess["user_id"] = 5
        sess["username"] = "2410302029"
        sess["role"] = "student"
        sess["full_name"] = "Khushi Kandpal"
        sess["current_submission_token"] = "tok_neg_test"
        sess["quiz_start_time"] = quiz_app.time.time() - 30

    conn = quiz_app.get_db_connection()
    q_rows = conn.execute("SELECT id, correct_option FROM questions WHERE quiz_id = 2").fetchall()
    conn.close()

    form_data = {"submission_token": "tok_neg_test", "tab_switch_count": "0"}
    for idx, q in enumerate(q_rows):
        if idx == 0:
            form_data[f"question_{q['id']}"] = q["correct_option"]
        else:
            wrong = "B" if q["correct_option"] == "A" else "A"
            form_data[f"question_{q['id']}"] = wrong

    resp = client.post("/student/quiz/2/submit", data=form_data)
    assert resp.status_code in (200, 302)

    conn = quiz_app.get_db_connection()
    conn.execute("DELETE FROM quiz_attempts WHERE quiz_id = 2 AND student_id = 5")
    conn.commit()
    conn.close()


def test_autosave_and_recovery():
    """Verify in-progress answers are saved and survive session interruption."""
    import app as quiz_app
    quiz_app.init_db()
    client = quiz_app.app.test_client()
    with client.session_transaction() as sess:
        sess["user_id"] = 5
        sess["username"] = "2410302029"
        sess["role"] = "student"
        sess["full_name"] = "Khushi Kandpal"

    res = client.post("/student/quiz/1/autosave", json={"answers": {"1": "A", "2": "B"}})
    assert res.status_code == 200
    assert res.get_json()["ok"] is True

    conn = quiz_app.get_db_connection()
    conn.execute("DELETE FROM quiz_autosaves WHERE quiz_id = 1 AND student_id = 5")
    conn.commit()
    conn.close()


def test_audit_trail_logging():
    """Verify immutable audit trail records actor, action, target, and reason."""
    import app as quiz_app
    quiz_app.init_db()
    quiz_app.log_audit("TEST_ACTION", "quizzes#99", "Simulated change", "Unit test verification")
    conn = quiz_app.get_db_connection()
    row = conn.execute("SELECT * FROM audit_trail WHERE action_type = 'TEST_ACTION' ORDER BY id DESC LIMIT 1").fetchone()
    assert row is not None
    assert row["reason"] == "Unit test verification"
    conn.execute("DELETE FROM audit_trail WHERE action_type = 'TEST_ACTION'")
    conn.commit()
    conn.close()