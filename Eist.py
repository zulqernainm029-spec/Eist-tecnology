
import os
import sqlite3
from functools import wraps
from html import escape

from flask import (
    Flask, request, redirect, url_for,
    session, flash, render_template_string, abort
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "eist-change-this-secret-key")

DB = "eist_database.db"

# --------------------------------------------------
# EIST TECHNOLOGY INFORMATION
# --------------------------------------------------

ACADEMY = {
    "name": "EIST Technology",
    "address": "Main G.T. Road, Amimya Colony, Lahore, Pakistan",
    "phone": "02196103902",
    "email": "zulqernainm029@gmail.com"
}

LOGO = "/static/eist-logo.webp"

COURSES = [
    ("Freelancing", "Learn professional freelancing and client management.", "Business"),
    ("Digital Marketing", "Learn digital marketing and online promotion.", "Marketing"),
    ("SEO", "Learn search engine optimization.", "Marketing"),
    ("WordPress", "Create and manage professional websites.", "Development"),
    ("Graphic Designing", "Learn professional graphic design.", "Creative"),
    ("Video Editing", "Learn video editing and content production.", "Creative"),
    ("E-commerce", "Learn online business management.", "Business"),
    ("QuickBooks", "Learn accounting and financial management.", "Business"),
    ("Virtual Assistant", "Learn remote business support skills.", "Business"),
    ("Full Stack Development with MERN", "Learn MongoDB, Express, React and Node.js.", "Development"),
    ("Cloud Computing", "Learn cloud services and deployment.", "Technology"),
    ("AI-assisted Software Development", "Develop software with AI tools.", "Technology"),
    ("3D Modelling", "Learn 3D design and modelling.", "Creative"),
    ("Shopify Development", "Build and customize Shopify stores.", "Development"),
    ("AI Automation", "Automate business workflows using AI.", "Technology"),
    ("Meta Ads", "Learn Facebook and Instagram advertising.", "Marketing")
]


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

def database():
    connection = sqlite3.connect(DB)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    db = database()

    db.executescript("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL,
            message TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS enrollments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course TEXT NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student_id, course)
        );
    """)

    db.commit()
    db.close()


# --------------------------------------------------
# WEBSITE DESIGN - HTML AND CSS INSIDE PYTHON
# --------------------------------------------------

STYLE = """
<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: Arial, sans-serif;
}

:root {
    --red: #B5121B;
    --black: #101010;
    --white: #FFFFFF;
    --gray: #777777;
    --light: #F5F5F5;
}

body {
    background: white;
    color: #222;
    line-height: 1.6;
}

a {
    text-decoration: none;
    color: inherit;
}

.topbar {
    background: var(--black);
    color: white;
    padding: 9px 6%;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    font-size: 12px;
}

header {
    background: white;
    padding: 12px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 2px 12px #0001;
}

.logo {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 23px;
    font-weight: bold;
    color: black;
}

.logo img {
    width: 65px;
    height: 65px;
    object-fit: contain;
}

.logo span {
    color: var(--red);
}

nav {
    display: flex;
    align-items: center;
    gap: 17px;
    flex-wrap: wrap;
}

nav a {
    font-size: 12px;
    font-weight: bold;
}

nav a:hover {
    color: var(--red);
}

.button {
    display: inline-block;
    background: var(--red);
    color: white;
    padding: 12px 22px;
    border: none;
    cursor: pointer;
    font-weight: bold;
    font-size: 13px;
    border-radius: 3px;
}

.button:hover {
    background: #850b12;
}

.hero {
    min-height: 510px;
    background:
        linear-gradient(90deg, #000e, #0007),
        url("https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1800&q=85")
        center/cover;
    color: white;
    display: flex;
    align-items: center;
    padding: 70px 9%;
}

.hero-content {
    max-width: 680px;
}

.hero small {
    color: #ff777d;
    font-weight: bold;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: Georgia, serif;
    font-size: clamp(40px, 6vw, 68px);
    line-height: 1.15;
    margin: 20px 0;
}

.hero p {
    color: #ddd;
    font-size: 17px;
    margin-bottom: 25px;
}

section {
    padding: 65px 7%;
}

.heading {
    text-align: center;
    margin-bottom: 35px;
}

.heading small {
    color: var(--red);
    font-weight: bold;
    letter-spacing: 2px;
}

.heading h2 {
    font: 38px Georgia, serif;
    color: black;
    margin: 8px 0;
}

.heading p {
    color: var(--gray);
}

.welcome {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: center;
}

.welcome h2 {
    font: 38px Georgia, serif;
    margin-bottom: 15px;
}

.welcome p {
    color: var(--gray);
    margin-bottom: 15px;
}

.welcome img {
    width: 100%;
    border-radius: 5px;
}

.stats {
    background: var(--black);
    color: white;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    text-align: center;
    padding: 35px 7%;
    gap: 20px;
}

.stats h2 {
    color: #ef454d;
    font: 36px Georgia;
}

.course-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
}

.course-card {
    padding: 23px;
    background: white;
    border: 1px solid #eee;
    border-bottom: 3px solid var(--red);
    transition: .2s;
}

.course-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px #0002;
}

.course-card small {
    color: var(--red);
    font-weight: bold;
}

.course-card h3 {
    font: bold 19px Georgia;
    margin: 10px 0;
}

.course-card p {
    color: var(--gray);
    font-size: 13px;
}

.course-card a {
    display: inline-block;
    color: var(--red);
    font-size: 12px;
    font-weight: bold;
    margin-top: 15px;
}

.light {
    background: var(--light);
}

.dark-section {
    background: var(--black);
    color: white;
    text-align: center;
}

.dark-section h2 {
    font: 35px Georgia;
    margin-bottom: 12px;
}

.page-title {
    background: linear-gradient(110deg, #111, #610d12);
    color: white;
    text-align: center;
    padding: 65px 7%;
}

.page-title h1 {
    font: 45px Georgia;
}

.page-title p {
    color: #ddd;
}

.content {
    max-width: 1050px;
    margin: auto;
}

.form-box {
    background: #f7f7f7;
    padding: 30px;
    max-width: 600px;
    margin: auto;
    border: 1px solid #eee;
}

.form-box h2 {
    margin-bottom: 20px;
}

input, select, textarea {
    display: block;
    width: 100%;
    padding: 13px;
    margin: 12px 0;
    border: 1px solid #ddd;
    background: white;
    font-size: 14px;
}

textarea {
    min-height: 110px;
}

.message {
    text-align: center;
    padding: 12px;
    margin: 10px auto;
    background: #eee;
    color: #333;
}

footer {
    background: #101010;
    color: white;
    padding: 45px 7% 20px;
}

.footer-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 30px;
}

footer h3, footer h4 {
    color: #ee444c;
    margin-bottom: 12px;
}

footer p, footer a {
    display: block;
    color: #bbb;
    font-size: 13px;
    margin: 6px 0;
}

.copyright {
    border-top: 1px solid #444;
    text-align: center;
    padding-top: 18px;
    margin-top: 30px;
    font-size: 12px;
}

ul {
    padding-left: 25px;
}

li {
    margin: 10px 0;
}

@media(max-width: 950px) {
    .course-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    header {
        flex-wrap: wrap;
    }

    nav {
        justify-content: center;
        margin-top: 12px;
    }
}

@media(max-width: 600px) {
    .welcome {
        grid-template-columns: 1fr;
    }

    .course-grid {
        grid-template-columns: 1fr;
    }

    .stats {
        grid-template-columns: repeat(2, 1fr);
    }

    .footer-grid {
        grid-template-columns: 1fr;
    }

    .topbar {
        flex-direction: column;
    }

    nav {
        gap: 12px;
    }

    .hero {
        min-height: 430px;
    }

    section {
        padding: 45px 6%;
    }
}
</style>
"""

BASE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ title }} | EIST Technology</title>
""" + STYLE + """
</head>
<body>

<div class="topbar">
    <span>📍 Main G.T. Road, Amimya Colony, Lahore</span>
    <span>☎ 02196103902 | ✉ zulqernainm029@gmail.com</span>
</div>

<header>
    <a href="/" class="logo">
        <img src="/static/eist-logo.webp" alt="EIST Logo">
        <div>EIST <span>Technology</span></div>
    </a>

    <nav>
        <a href="/">Home</a>
        <a href="/about">About</a>
        <a href="/courses">Courses</a>
        <a href="/how-it-works">How It Works</a>
        <a href="/events">Events</a>
        <a href="/blog">Blog</a>
        <a href="/faq">FAQs</a>
        <a href="/contact">Contact</a>

        {% if session.get('student_id') %}
            <a href="/dashboard">Dashboard</a>
            <a href="/logout" class="button">Logout</a>
        {% else %}
            <a href="/login">Login</a>
            <a href="/register" class="button">Register</a>
        {% endif %}
    </nav>
</header>

{% for category, message in get_flashed_messages(with_categories=true) %}
<div class="message">{{ message }}</div>
{% endfor %}

{{ content|safe }}

<footer>
    <div class="footer-grid">
        <div>
            <h3>EIST Technology</h3>
            <p>Learn modern technology and professional digital skills.</p>
        </div>
        <div>
            <h4>Quick Links</h4>
            <a href="/">Home</a>
            <a href="/courses">Courses</a>
            <a href="/about">About Us</a>
            <a href="/contact">Contact</a>
        </div>
        <div>
            <h4>Contact Information</h4>
            <p>Main G.T. Road, Amimya Colony, Lahore, Pakistan</p>
            <p>02196103902</p>
            <p>zulqernainm029@gmail.com</p>
        </div>
    </div>
    <div class="copyright">
        © 2026 EIST Technology. All Rights Reserved.
    </div>
</footer>

</body>
</html>
"""


def page(title, content):
    return render_template_string(
        BASE,
        title=title,
        content=content
    )


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if not session.get("student_id"):
            flash("Please login first.", "warning")
            return redirect("/login")
        return function(*args, **kwargs)
    return wrapper


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():

    course_html = ""

    for i, course in enumerate(COURSES[:8], 1):
        course_html += f"""
        <div class="course-card">
            <small>COURSE {i:02d}</small>
            <h3>{escape(course[0])}</h3>
            <p>{escape(course[1])}</p>
            <a href="/courses">VIEW COURSE →</a>
        </div>
        """

    content = f"""
    <section class="hero">
        <div class="hero-content">
            <small>WELCOME TO EIST TECHNOLOGY</small>
            <h1>Learn Today.<br>Lead Tomorrow.</h1>
            <p>
                Build your future with modern technology,
                digital skills and professional education.
            </p>
            <a class="button" href="/courses">EXPLORE COURSES</a>
            <a class="button" href="/contact">JOIN US</a>
        </div>
    </section>

    <section class="welcome">
        <div>
            <h2>Welcome to EIST Technology</h2>
            <p>
                We provide learning opportunities in modern technology,
                freelancing, digital marketing, programming,
                artificial intelligence and creative skills.
            </p>
            <p>
                Explore our courses and select the skill
                you want to develop.
            </p>
            <a href="/about" class="button">ABOUT OUR ACADEMY</a>
        </div>

        <img src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=900&q=85">
    </section>

    <div class="stats">
        <div><h2>16+</h2>Professional Courses</div>
        <div><h2>4</h2>Learning Categories</div>
        <div><h2>AI</h2>Modern Technology</div>
        <div><h2>IT</h2>Digital Skills</div>
    </div>

    <section class="light">
        <div class="heading">
            <small>OUR PROGRAMS</small>
            <h2>Explore Our Courses</h2>
            <p>Choose your learning path.</p>
        </div>

        <div class="course-grid">
            {course_html}
        </div>

        <br>
        <center><a class="button" href="/courses">VIEW ALL COURSES</a></center>
    </section>

    <section class="dark-section">
        <h2>Start Your Digital Journey</h2>
        <p>Choose your course and contact our academy.</p>
        <br>
        <a class="button" href="/contact">APPLY NOW</a>
    </section>
    """

    return page("Home", content)


# --------------------------------------------------
# COURSES PAGE
# --------------------------------------------------

@app.route("/courses")
def courses():

    category = request.args.get("category", "")

    selected = [
        c for c in COURSES
        if not category or c[2] == category
    ]

    cards = ""

    for course in selected:
        cards += f"""
        <div class="course-card">
            <small>{escape(course[2])}</small>
            <h3>{escape(course[0])}</h3>
            <p>{escape(course[1])}</p>
            <a href="/course/{COURSES.index(course)}">VIEW DETAILS →</a>
        </div>
        """

    categories = sorted(set(c[2] for c in COURSES))

    filters = '<a class="button" href="/courses">ALL COURSES</a> '

    for cat in categories:
        filters += (
            f'<a class="button" href="/courses?category={cat}">'
            f'{escape(cat.upper())}</a> '
        )

    content = f"""
    <div class="page-title">
        <h1>Our Courses</h1>
        <p>Explore professional courses at EIST Technology.</p>
    </div>

    <section class="light">
        <div class="heading">
            <small>LEARNING PROGRAMS</small>
            <h2>Choose Your Course</h2>
        </div>

        <center>{filters}</center>
        <br>

        <div class="course-grid">
            {cards}
        </div>
    </section>
    """

    return page("Courses", content)


# --------------------------------------------------
# COURSE DETAILS
# --------------------------------------------------

@app.route("/course/<int:course_id>")
def course_detail(course_id):

    if course_id < 0 or course_id >= len(COURSES):
        abort(404)

    course = COURSES[course_id]

    content = f"""
    <div class="page-title">
        <h1>{escape(course[0])}</h1>
        <p>{escape(course[2])}</p>
    </div>

    <section>
        <div class="content">
            <h2>About This Course</h2>
            <p>{escape(course[1])}</p>

            <br>
            <h3>Course Information</h3>
            <ul>
                <li>Course: {escape(course[0])}</li>
                <li>Category: {escape(course[2])}</li>
                <li>Contact the academy for duration and fee details.</li>
            </ul>

            <br>
            <a class="button" href="/contact">APPLY FOR THIS COURSE</a>
        </div>
    </section>
    """

    return page(course[0], content)


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

@app.route("/about")
def about():

    content = """
    <div class="page-title">
        <h1>About EIST Technology</h1>
        <p>Our academy and learning vision.</p>
    </div>

    <section>
        <div class="content">
            <h2>Who We Are</h2>
            <p>
                EIST Technology focuses on modern digital education,
                professional skills and technology learning.
            </p>
            <br>
            <h2>Our Mission</h2>
            <p>
                Our mission is to help students develop useful
                technology skills and prepare for digital opportunities.
            </p>
            <br>
            <h2>Our Courses</h2>
            <p>
                We offer courses in freelancing, programming,
                AI automation, digital marketing, design and more.
            </p>
        </div>
    </section>
    """

    return page("About Us", content)


# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------

@app.route("/how-it-works")
def how_it_works():

    content = """
    <div class="page-title">
        <h1>How It Works</h1>
        <p>Your learning journey at EIST Technology.</p>
    </div>

    <section>
        <div class="content">
            <h2>Step 1: Explore Courses</h2>
            <p>Browse our available courses.</p><br>

            <h2>Step 2: Create an Account</h2>
            <p>Register as a student on our website.</p><br>

            <h2>Step 3: Apply</h2>
            <p>Submit your admission inquiry.</p><br>

            <h2>Step 4: Confirmation</h2>
            <p>Our academy can contact you about admission.</p><br>

            <h2>Step 5: Start Learning</h2>
            <p>Follow the learning instructions provided by the academy.</p>
        </div>
    </section>
    """

    return page("How It Works", content)


# --------------------------------------------------
# EVENTS
# --------------------------------------------------

@app.route("/events")
def events():

    content = """
    <div class="page-title">
        <h1>News & Events</h1>
        <p>Latest updates from EIST Technology.</p>
    </div>

    <section class="light">
        <div class="content">
            <h2>Academy Announcements</h2>
            <p>New admission and course announcements will appear here.</p>
            <br>
            <h2>Workshops</h2>
            <p>Workshop schedules and technology sessions can be published here.</p>
            <br>
            <h2>Student Activities</h2>
            <p>Updates about student learning activities will appear here.</p>
        </div>
    </section>
    """

    return page("News & Events", content)


# --------------------------------------------------
# BLOG
# --------------------------------------------------

@app.route("/blog")
def blog():

    articles = [
        ("Getting Started with Freelancing",
         "Understand the basic skills required to start freelancing."),
        ("Introduction to Artificial Intelligence",
         "Explore how artificial intelligence is changing technology."),
        ("Why Learn Web Development?",
         "Discover how websites and web applications are developed."),
        ("Understanding Digital Marketing",
         "Learn the foundations of digital marketing.")
    ]

    html = ""

    for title, description in articles:
        html += f"""
        <div class="course-card">
            <h3>{escape(title)}</h3>
            <p>{escape(description)}</p>
            <a href="/contact">CONTACT US →</a>
        </div>
        """

    content = f"""
    <div class="page-title">
        <h1>EIST Technology Blog</h1>
        <p>Technology and digital learning articles.</p>
    </div>
    <section class="light">
        <div class="course-grid">{html}</div>
    </section>
    """

    return page("Blog", content)


# --------------------------------------------------
# FAQ
# --------------------------------------------------

@app.route("/faq")
def faq():

    questions = [
        ("How can I apply?",
         "Visit our Contact page and submit an admission inquiry."),
        ("Which courses are available?",
         "We currently list 16 professional courses."),
        ("Where is EIST Technology located?",
         ACADEMY["address"]),
        ("How can I contact the academy?",
         ACADEMY["phone"] + " | " + ACADEMY["email"]),
        ("What are the course fees?",
         "Contact the academy for current fee information."),
        ("Are classes online or physical?",
         "Contact the academy to confirm the current class arrangements.")
    ]

    html = ""

    for question, answer in questions:
        html += f"""
        <details style="padding:20px;border-bottom:1px solid #ddd">
            <summary><b>{escape(question)}</b></summary>
            <p>{escape(answer)}</p>
        </details>
        """

    content = f"""
    <div class="page-title">
        <h1>Frequently Asked Questions</h1>
        <p>Find answers to common questions.</p>
    </div>
    <section><div class="content">{html}</div></section>
    """

    return page("FAQs", content)


# --------------------------------------------------
# CONTACT AND ADMISSION
# --------------------------------------------------

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        course = request.form.get("course", "")
        message = request.form.get("message", "").strip()

        if (
            not name or not email or not phone
            or course not in [c[0] for c in COURSES]
        ):
            flash("Please complete all required fields.", "danger")

        else:
            db = database()

            db.execute("""
                INSERT INTO inquiries
                (name, email, phone, course, message)
                VALUES (?, ?, ?, ?, ?)
            """, (name, email, phone, course, message))

            db.commit()
            db.close()

            flash("Your admission inquiry has been submitted!", "success")

            return redirect("/contact")

    options = "".join(
        f'<option value="{escape(c[0])}">{escape(c[0])}</option>'
        for c in COURSES
    )

    content = f"""
    <div class="page-title">
        <h1>Contact EIST Technology</h1>
        <p>Get information about courses and admissions.</p>
    </div>

    <section class="welcome">
        <div>
            <h2>Contact Information</h2>
            <p><b>Academy:</b> EIST Technology</p>
            <p><b>Address:</b> {escape(ACADEMY["address"])}</p>
            <p><b>Phone:</b> {escape(ACADEMY["phone"])}</p>
            <p><b>Email:</b> {escape(ACADEMY["email"])}</p>
        </div>

        <form class="form-box" method="POST">
            <h2>Admission Inquiry</h2>

            <input name="name" placeholder="Full Name" required>
            <input name="email" type="email" placeholder="Email" required>
            <input name="phone" placeholder="Mobile Number" required>

            <select name="course" required>
                <option value="">Select Course</option>
                {options}
            </select>

            <textarea name="message" placeholder="Your Message"></textarea>

            <button class="button" type="submit">
                SUBMIT INQUIRY
            </button>
        </form>
    </section>
    """

    return page("Contact", content)


# --------------------------------------------------
# STUDENT REGISTRATION
# --------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")

        else:
            db = database()

            try:
                db.execute("""
                    INSERT INTO students (name, email, password)
                    VALUES (?, ?, ?)
                """, (
                    name,
                    email,
                    generate_password_hash(password)
                ))

                db.commit()

                flash("Account created. Please login.", "success")
                return redirect("/login")

            except sqlite3.IntegrityError:
                flash("This email is already registered.", "danger")

            finally:
                db.close()

    content = """
    <div class="page-title"><h1>Student Registration</h1></div>

    <section>
        <form class="form-box" method="POST">
            <h2>Create Account</h2>
            <input name="name" placeholder="Full Name" required>
            <input name="email" type="email" placeholder="Email" required>
            <input name="password" type="password"
                   placeholder="Password - minimum 8 characters"
                   minlength="8" required>
            <button class="button">REGISTER</button>
            <p>Already registered? <a href="/login">Login</a></p>
        </form>
    </section>
    """

    return page("Register", content)


# --------------------------------------------------
# STUDENT LOGIN
# --------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        db = database()

        student = db.execute(
            "SELECT * FROM students WHERE email=?",
            (email,)
        ).fetchone()

        db.close()

        if student and check_password_hash(student["password"], password):

            session.clear()
            session["student_id"] = student["id"]
            session["student_name"] = student["name"]

            return redirect("/dashboard")

        flash("Incorrect email or password.", "danger")

    content = """
    <div class="page-title"><h1>Student Login</h1></div>

    <section>
        <form class="form-box" method="POST">
            <h2>Login to Your Account</h2>
            <input name="email" type="email" placeholder="Email" required>
            <input name="password" type="password" placeholder="Password" required>
            <button class="button">LOGIN</button>
            <p>New student? <a href="/register">Register</a></p>
        </form>
    </section>
    """

    return page("Login", content)


# --------------------------------------------------
# STUDENT DASHBOARD
# --------------------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():

    db = database()

    enrollments = db.execute("""
        SELECT course FROM enrollments
        WHERE student_id=?
    """, (session["student_id"],)).fetchall()

    db.close()

    selected = [item["course"] for item in enrollments]

    html = ""

    for course in selected:
        html += f"""
        <div class="course-card">
            <h3>{escape(course)}</h3>
            <p>Added to your student dashboard.</p>
        </div>
        """

    if not html:
        html = """
        <h3>You have not selected a course yet.</h3>
        <br>
        <a class="button" href="/courses">EXPLORE COURSES</a>
        """

    content = f"""
    <div class="page-title">
        <h1>Welcome {escape(session.get("student_name", "Student"))}</h1>
        <p>Your student dashboard.</p>
    </div>

    <section>
        <h2>My Courses</h2>
        <br>
        <div class="course-grid">{html}</div>
    </section>
    """

    return page("Dashboard", content)


# --------------------------------------------------
# ENROLLMENT
# --------------------------------------------------

@app.route("/enroll/<int:course_id>", methods=["POST"])
@login_required
def enroll(course_id):

    if course_id < 0 or course_id >= len(COURSES):
        abort(404)

    course = COURSES[course_id][0]

    db = database()

    db.execute("""
        INSERT OR IGNORE INTO enrollments
        (student_id, course)
        VALUES (?, ?)
    """, (session["student_id"], course))

    db.commit()
    db.close()

    flash("Course added to your dashboard.", "success")

    return redirect("/dashboard")


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# --------------------------------------------------
# ERROR PAGE
# --------------------------------------------------

@app.errorhandler(404)
def not_found(error):

    content = """
    <section class="dark-section">
        <h2>404 - Page Not Found</h2>
        <p>The requested page does not exist.</p>
        <br>
        <a class="button" href="/">GO HOME</a>
    </section>
    """

    return page("404", content), 404


# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    initialize_database()
    app.run(host="127.0.0.1", port=5000, debug=True)
