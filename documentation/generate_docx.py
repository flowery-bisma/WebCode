"""
Generate Khaadi Semester Project Documentation as .docx
Run: pip install python-docx && python documentation/generate_docx.py
"""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "documentation" / "Khaadi_Semester_Project_Documentation.docx"


def set_cell_shading(cell, color_hex: str):
    tc_pr = cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color_hex)
    shd.set(qn("w:val"), "clear")
    tc_pr.append(shd)


def screenshot_placeholder(doc: Document, caption: str):
    """Gray box + caption for screenshots to add later."""
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, "F2F2F2")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"\n[ INSERT SCREENSHOT ]\n\n{caption}\n\n")
    run.italic = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    doc.add_paragraph()


def add_table(doc: Document, headers: list, rows: list):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = str(h)
        for p in t.rows[0].cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            t.rows[ri + 1].cells[ci].text = str(val)
    doc.add_paragraph()


def h1(doc, text):
    doc.add_heading(text, level=0)


def h2(doc, text):
    doc.add_heading(text, level=1)


def h3(doc, text):
    doc.add_heading(text, level=2)


def h4(doc, text):
    doc.add_heading(text, level=3)


def para(doc, text, bold=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    if bold:
        r.bold = True
    return p


def bullets(doc, items: list):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def code_block(doc, text: str):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(9)
    p.paragraph_format.left_indent = Inches(0.3)


def page_break(doc):
    doc.add_page_break()


def build_document() -> Document:
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    # ==================== TITLE PAGE ====================
    for _ in range(6):
        doc.add_paragraph()
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("Khaadi — Premium Fashion & Textiles\nE-Commerce Web Application")
    r.bold = True
    r.font.size = Pt(22)

    doc.add_paragraph()
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.add_run("Complete Semester Project Documentation").font.size = Pt(14)

    doc.add_paragraph()
    info = [
        ("Submitted By", "Member 1 – Project Manager\nMember 2 – Business Analyst\nMember 3 – Frontend Developer\nMember 4 – QA Engineer\nMember 5 – UI/UX Designer"),
        ("Submitted To", "[Teacher Name]"),
        ("Department", "[Department Name]"),
        ("University", "[University Name]"),
        ("Semester", "[Semester Name]"),
        ("Submission Date", "[Date]"),
    ]
    for label, val in info:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(f"{label}: ").bold = True
        p.add_run(val)

    screenshot_placeholder(doc, "Title Page / Cover Page Design")
    page_break(doc)

    # ==================== TABLE OF CONTENTS ====================
    h1(doc, "Table of Contents")
    toc_items = [
        "1. Project Proposal",
        "2. Software Requirements Specification (SRS)",
        "3. Project Planning",
        "4. System Design",
        "5. Development Documentation",
        "6. Testing & QA Documentation",
        "7. Bug Reporting & Tracking",
        "8. Automation Testing",
        "9. Deployment",
        "10. Final Presentation Summary",
        "11. Conclusion",
        "12. Future Enhancements",
        "Appendix A – Screenshots Checklist",
        "Appendix B – References",
        "Appendix C – Commands",
    ]
    for item in toc_items:
        doc.add_paragraph(item)
    para(doc, "Note: In Microsoft Word, use References → Table of Contents to auto-update if you add heading styles.")
    page_break(doc)

    # ==================== 1. PROJECT PROPOSAL ====================
    h1(doc, "1. PROJECT PROPOSAL")

    h2(doc, "1.1 Project Introduction")
    para(doc, "This project is a web-based E-Commerce platform inspired by Khaadi, a premium Pakistani fashion and textiles brand. The system allows users to browse fabrics and ready-to-wear (Pret) collections, view product details, filter and search products, manage a shopping cart, and explore brand information through multiple static web pages.")
    para(doc, "The application is built as a client-side web application using HTML, CSS, and JavaScript, with product data stored in a JavaScript mock database and cart persistence via localStorage. A comprehensive Selenium automation test suite (32 tests) validates UI behavior, and a test results dashboard displays pass/fail status for each automated test on one page.")
    screenshot_placeholder(doc, "Project Homepage — index.html")

    h2(doc, "1.2 Problem Statement")
    bullets(doc, [
        "Clear product categorization (Fabrics, Pret, New In, Sale, InstKhaadi)",
        "Fast, intuitive navigation across many pages",
        "Reliable cart functionality without a full backend during prototyping",
        "Consistent UI/UX aligned with brand identity",
        "Verifiable quality through repeatable automated testing",
    ])
    para(doc, "Many student and prototype e-commerce sites lack structured testing and documentation. This project addresses that gap by delivering a complete front-end shopping experience with documented requirements, test cases, Selenium automation, and a visual QA dashboard.")

    h2(doc, "1.3 Objectives")
    add_table(doc, ["#", "Objective"], [
        ["1", "Develop a responsive, multi-page Khaadi-style e-commerce website with product listing, detail views, and shopping cart."],
        ["2", "Implement client-side product management (mock database), search, filters, and localStorage-based cart."],
        ["3", "Design and execute manual and automated test plans using Selenium + pytest (32 automated tests)."],
        ["4", "Provide a test results dashboard (test-dashboard.html) for one-page visibility of all test outcomes."],
        ["5", "Document the full software lifecycle (SRS, design, development, testing, deployment) for semester submission."],
    ])

    h2(doc, "1.4 Scope of Project")
    h3(doc, "In Scope")
    bullets(doc, [
        "Homepage with hero slider, category tiles, and new arrivals grid",
        "Category pages: Fabric, Pret, New In, Sale, InstKhaadi",
        "Product detail page with size selection and Add to Bag",
        "Shopping cart (add, remove, order summary)",
        "Informational pages: About, Contact, Sustainability, Shipping, Returns, Terms, Privacy, Size Guide",
        "Search and filter (price, color, size) on catalog pages",
        "Selenium WebDriver automation with pytest",
        "Automated HTML test report dashboard",
    ])
    h3(doc, "Out of Scope (Future)")
    bullets(doc, [
        "Real user authentication and server-side database",
        "Live payment gateway integration",
        "Admin panel for inventory management",
        "Mobile native application",
    ])

    h2(doc, "1.5 Target Users")
    add_table(doc, ["User Type", "Description"], [
        ["Customers", "Browse products, search/filter, add to cart, view policies and contact information."],
        ["Admin", "(Future) Manage products, orders, and users — not implemented in current prototype."],
        ["Vendors", "(Future) Third-party sellers — not in current scope."],
        ["QA / Developers", "Run Selenium tests and view test-dashboard.html for quality assurance."],
    ])
    screenshot_placeholder(doc, "Target user browsing catalog — fabric.html")

    h2(doc, "1.6 Proposed Features")
    add_table(doc, ["Feature", "Status", "Description"], [
        ["User Authentication", "Planned (Future)", "Login/registration not in current static build"],
        ["Product Management", "Implemented", "Mock products array in script.js"],
        ["Product Catalog", "Implemented", "Fabric, Pret, New In, Sale, InstKhaadi"],
        ["Shopping Cart", "Implemented", "localStorage + cart.html"],
        ["Search & Filters", "Implemented", "Search bar, price, color, size filters"],
        ["Product Detail", "Implemented", "Dynamic load via ?id= query parameter"],
        ["Test Dashboard", "Implemented", "test-dashboard.html"],
        ["Automation Testing", "Implemented", "32 Selenium tests via pytest"],
    ])
    screenshot_placeholder(doc, "Shopping cart page — cart.html")

    h2(doc, "1.7 Technologies Used")
    add_table(doc, ["Layer", "Technology"], [
        ["Frontend", "HTML5, CSS3, JavaScript (Vanilla)"],
        ["Backend", "None (static site; mock data in JavaScript)"],
        ["Database", "None (localStorage for cart)"],
        ["Automation", "Selenium 4, pytest, webdriver-manager, Python 3.10+"],
        ["Browser", "Google Chrome"],
        ["Tools", "VS Code, GitHub, pytest, Chrome DevTools"],
    ])

    h2(doc, "1.8 Team Roles")
    add_table(doc, ["Member", "Role", "Responsibilities"], [
        ["Member 1", "Project Manager", "Planning, timeline, milestone tracking, documentation"],
        ["Member 2", "Business Analyst", "SRS, user stories, requirements"],
        ["Member 3", "Developer", "HTML/CSS/JS, script.js, page integration"],
        ["Member 4", "QA Engineer", "Test plan, Selenium scripts, bug reporting, dashboard"],
        ["Member 5", "UI/UX Designer", "Wireframes, mockups, Khaadi brand styling"],
    ])
    screenshot_placeholder(doc, "Team working / project planning board")
    page_break(doc)

    # ==================== 2. SRS ====================
    h1(doc, "2. SOFTWARE REQUIREMENTS SPECIFICATION (SRS)")

    h2(doc, "2.1 Introduction")
    h3(doc, "Purpose")
    para(doc, "This SRS defines the functional and non-functional requirements for the Khaadi E-Commerce Web Application and its Selenium-based quality assurance module.")
    h3(doc, "Scope")
    bullets(doc, [
        "Public-facing web pages for product discovery and cart management",
        "Client-side rendering of products from a mock catalog",
        "Automated browser tests covering navigation, catalog, cart, and product detail",
        "Generated dashboard reporting per-test pass/fail results",
    ])
    h3(doc, "Definitions")
    add_table(doc, ["Term", "Definition"], [
        ["Pret", "Ready-to-wear clothing category"],
        ["InstKhaadi", "Social-style product showcase (masonry grid)"],
        ["SRS", "Software Requirements Specification"],
        ["Selenium", "Browser automation framework"],
        ["localStorage", "Browser API for persisting cart data locally"],
    ])

    h2(doc, "2.2 Overall Description")
    para(doc, "The system is a standalone static website opened via HTTP. script.js initializes pages on DOMContentLoaded, renders product grids, handles cart, search, and filters. Selenium tests launch Chrome and assert UI state.")
    screenshot_placeholder(doc, "High-level system context diagram")
    h3(doc, "User Classes")
    add_table(doc, ["Class", "Access"], [
        ["Customer (Guest)", "Full browse and cart (no login required)"],
        ["Admin", "Future enhancement"],
        ["Staff / QA", "Run pytest, view test dashboard"],
    ])
    h3(doc, "Operating Environment")
    add_table(doc, ["Environment", "Specification"], [
        ["OS", "Windows 10/11"],
        ["Browsers", "Chrome (latest), Edge, Firefox"],
        ["Test runtime", "Python 3.10+, Chrome + ChromeDriver"],
        ["Server", "Python http.server (pytest fixture)"],
    ])

    h2(doc, "2.3 Functional Requirements")
    add_table(doc, ["ID", "Requirement"], [
        ["FR-1", "User shall view homepage with hero slider, categories, and 6 new arrivals."],
        ["FR-2", "User shall navigate via header: Home, Fabric, Pret, New In, Sale, InstKhaadi, Now Happening."],
        ["FR-3", "User shall open product detail via product card with ?id= parameter."],
        ["FR-4", "User shall add products to cart; cart count updates in header."],
        ["FR-5", "User shall view cart with items, quantities, subtotal, empty state."],
        ["FR-6", "User shall remove items from cart dynamically."],
        ["FR-7", "User shall search products on Fabric page."],
        ["FR-8", "User shall filter by price, color, and size on Fabric page."],
        ["FR-9", "User shall select size on product detail page."],
        ["FR-10", "System shall persist cart in localStorage."],
        ["FR-11", "QA shall run Selenium tests and view test-dashboard.html."],
        ["FR-12", "User shall access About, Contact, Shipping, Returns, Terms, Privacy, Size Guide."],
    ])
    screenshot_placeholder(doc, "Functional flow — browse to cart")

    h2(doc, "2.4 Non-Functional Requirements")
    add_table(doc, ["ID", "Requirement"], [
        ["NFR-1", "Pages should load within 3 seconds on local HTTP server."],
        ["NFR-2", "UI shall follow Khaadi branding (accent red #c41e3a)."],
        ["NFR-3", "Layout readable on desktop 1920×1080."],
        ["NFR-4", "Cart data persists in localStorage."],
        ["NFR-5", "Automated tests document pass/fail per test case."],
        ["NFR-6", "Modular HTML pages and shared styles.css / script.js."],
        ["NFR-7", "Test dashboard groups all tests by module on one page."],
    ])

    h2(doc, "2.5 Use Case Diagram")
    para(doc, "Actors: Customer (Guest), QA Engineer, Admin (Future). System boundary: Khaadi E-Commerce Web Application.")
    screenshot_placeholder(doc, "Use Case Diagram — export from documentation/diagrams/use-case-diagram.html or Mermaid Live")
    h3(doc, "Use Case Summary")
    add_table(doc, ["ID", "Use Case", "Actor", "Page"], [
        ["UC-01", "Browse Homepage", "Customer", "index.html"],
        ["UC-02", "Navigate Site Menu", "Customer", "Header nav"],
        ["UC-03", "View Product Catalog", "Customer", "fabric, pret, new-in, sale"],
        ["UC-04", "View Product Detail", "Customer", "product-detail.html"],
        ["UC-05", "Select Product Size", "Customer", "product-detail.html"],
        ["UC-06", "Search Products", "Customer", "fabric.html"],
        ["UC-07", "Filter Products", "Customer", "fabric.html"],
        ["UC-08", "Add to Bag", "Customer", "script.js / cart"],
        ["UC-09", "View Shopping Cart", "Customer", "cart.html"],
        ["UC-10", "Remove from Cart", "Customer", "cart.html"],
        ["UC-11", "View Order Summary", "Customer", "cart.html"],
        ["UC-12", "Read Info Pages", "Customer", "about, contact, policies"],
        ["UC-13", "View InstKhaadi Feed", "Customer", "instakhaadi.html"],
        ["UC-14", "Run Selenium Tests", "QA", "pytest"],
        ["UC-15", "View Test Dashboard", "QA", "test-dashboard.html"],
        ["UC-16", "Manage Products", "Admin", "Future"],
    ])
    screenshot_placeholder(doc, "Customer flow diagram")

    h2(doc, "2.6 Use Case Descriptions")
    h3(doc, "UC-01: Add Product to Cart")
    add_table(doc, ["Field", "Description"], [
        ["Actor", "Customer"],
        ["Preconditions", "User on homepage or catalog; products rendered"],
        ["Main Flow", "1. Click Add to Bag  2. ID added to localStorage  3. Cart count updates  4. Button shows Added!"],
        ["Postconditions", "Cart contains product; count visible on cart icon"],
    ])
    screenshot_placeholder(doc, "Add to Bag button and cart count")

    h3(doc, "UC-02: Search Products")
    add_table(doc, ["Field", "Description"], [
        ["Actor", "Customer"],
        ["Preconditions", "User on Fabric page"],
        ["Main Flow", "Enter text → Click Search → Grid updates with matches or 'No products found'"],
    ])
    screenshot_placeholder(doc, "Search bar on fabric.html")

    h3(doc, "UC-03: Run Automation Tests")
    add_table(doc, ["Field", "Description"], [
        ["Actor", "QA Engineer"],
        ["Preconditions", "Python, pytest, Selenium, Chrome installed"],
        ["Main Flow", "Run pytest → Server starts → Chrome runs tests → Dashboard regenerated"],
    ])
    screenshot_placeholder(doc, "test-dashboard.html summary view")

    h2(doc, "2.7 User Stories")
    add_table(doc, ["ID", "User Story"], [
        ["US-1", "As a customer, I want to browse by category so I find fabrics and pret easily."],
        ["US-2", "As a customer, I want to add items to my bag so I can buy multiple products."],
        ["US-3", "As a customer, I want product details and sizes for informed choices."],
        ["US-4", "As a customer, I want search and filter to narrow options quickly."],
        ["US-5", "As a customer, I want shipping/return policies to trust the brand."],
        ["US-6", "As QA, I want automated Selenium tests to catch regressions."],
        ["US-7", "As QA, I want a single-page test dashboard for presentation."],
    ])
    page_break(doc)

    # ==================== 3. PROJECT PLANNING ====================
    h1(doc, "3. PROJECT PLANNING")

    h2(doc, "3.1 Work Breakdown Structure (WBS)")
    code_block(doc, """Khaadi E-Commerce Project
├── 1. Requirement Gathering (SRS, user stories)
├── 2. Design (wireframes, 17 HTML pages, CSS system)
├── 3. Development (HTML, script.js, styling)
├── 4. Testing (manual, 32 Selenium tests, dashboard)
├── 5. Deployment (static hosting)
└── 6. Documentation & Presentation""")
    screenshot_placeholder(doc, "WBS diagram or Gantt chart")

    h2(doc, "3.2 Project Timeline")
    add_table(doc, ["Task", "Start Date", "End Date"], [
        ["Requirement Gathering", "[Date]", "[Date]"],
        ["SRS & Planning", "[Date]", "[Date]"],
        ["UI/UX Design", "[Date]", "[Date]"],
        ["Frontend Development", "[Date]", "[Date]"],
        ["Manual Testing", "[Date]", "[Date]"],
        ["Selenium Automation", "[Date]", "[Date]"],
        ["Documentation", "[Date]", "[Date]"],
        ["Deployment", "[Date]", "[Date]"],
        ["Final Presentation", "[Date]", "[Date]"],
    ])

    h2(doc, "3.3 Milestones")
    add_table(doc, ["Milestone", "Deadline"], [
        ["Project Proposal Submission", "[Date]"],
        ["SRS Completion", "[Date]"],
        ["Frontend Pages Complete", "[Date]"],
        ["Selenium Tests (32) Passing", "[Date]"],
        ["Final Documentation Submission", "[Date]"],
        ["Viva / Presentation", "[Date]"],
    ])

    h2(doc, "3.4 Risk Management")
    add_table(doc, ["Risk", "Impact", "Solution"], [
        ["Delay in development", "High", "WBS milestones; divide tasks among team"],
        ["Bugs in cart/localStorage", "Medium", "Continuous manual + Selenium testing"],
        ["Selenium click intercepted", "Medium", "safe_click() helper in tests"],
        ["Chrome/driver mismatch", "Medium", "webdriver-manager auto-download"],
        ["No backend for orders", "Low", "Document as prototype; plan future API"],
    ])

    h2(doc, "3.5 JIRA/Trello Management")
    para(doc, "Sprint planning: Backlog (US-1 to US-7) → To Do → In Progress → Done with linked commits.")
    screenshot_placeholder(doc, "JIRA or Trello board with project tasks")
    screenshot_placeholder(doc, "Sample sprint backlog / issue ticket")
    page_break(doc)

    # ==================== 4. SYSTEM DESIGN ====================
    h1(doc, "4. SYSTEM DESIGN")

    h2(doc, "4.1 System Architecture")
    code_block(doc, """User Browser: HTML Pages + styles.css + script.js → localStorage (cart)

Automation Layer: pytest → Chrome WebDriver → Local HTTP Server
                  → test-dashboard.html + test-results/results.json""")
    screenshot_placeholder(doc, "System architecture diagram — draw.io / Lucidchart")

    h2(doc, "4.2 Database Design (ERD)")
    para(doc, "Current implementation uses client-side data. Logical ERD below is for future backend integration.")
    screenshot_placeholder(doc, "ER Diagram — Users, Products, Categories, Cart, Orders")

    h2(doc, "4.3 Database Tables (Future Backend)")
    h3(doc, "Products Table")
    add_table(doc, ["Field", "Type", "Description"], [
        ["product_id", "INT", "Primary key"],
        ["name", "VARCHAR(255)", "Product name"],
        ["category", "VARCHAR(50)", "fabric, ready-to-wear, new-in, sale"],
        ["price", "DECIMAL(10,2)", "Current price PKR"],
        ["image_url", "VARCHAR(500)", "Image path"],
        ["description", "TEXT", "Product description"],
    ])
    h3(doc, "Users Table (Future)")
    add_table(doc, ["Field", "Type"], [
        ["user_id", "INT"],
        ["username", "VARCHAR(100)"],
        ["email", "VARCHAR(255)"],
        ["password_hash", "VARCHAR(255)"],
    ])
    para(doc, "Current mock data: 16+ products in script.js products array.")

    h2(doc, "4.4 UI/UX Design")
    h3(doc, "Wireframes")
    screenshot_placeholder(doc, "Wireframe — Homepage")
    screenshot_placeholder(doc, "Wireframe — Product listing page")
    screenshot_placeholder(doc, "Wireframe — Product detail page")
    screenshot_placeholder(doc, "Wireframe — Cart page")
    h3(doc, "Mockups")
    screenshot_placeholder(doc, "Mockup — Homepage hero and categories")
    screenshot_placeholder(doc, "Mockup — Fabric catalog with filters")
    screenshot_placeholder(doc, "Mockup — Mobile responsive view")
    h3(doc, "Design System")
    add_table(doc, ["Element", "Value"], [
        ["Accent color", "#c41e3a (Khaadi red)"],
        ["Header", "Fixed black bar, uppercase logo"],
        ["Components", "Product cards, buttons, filters, masonry grid"],
    ])

    h2(doc, "4.5 UML Diagrams")
    screenshot_placeholder(doc, "Class Diagram — Product, Cart, PageRenderer")
    screenshot_placeholder(doc, "Activity Diagram — Add to Cart flow")
    screenshot_placeholder(doc, "Sequence Diagram — Load Product Detail")
    screenshot_placeholder(doc, "State Diagram — Cart: Empty → Items → Removed → Empty")
    page_break(doc)

    # ==================== 5. DEVELOPMENT ====================
    h1(doc, "5. DEVELOPMENT DOCUMENTATION")

    h2(doc, "5.1 Modules Implemented")
    add_table(doc, ["Module", "File(s)", "Description"], [
        ["Homepage", "index.html", "Hero slider, categories, new arrivals"],
        ["Catalog", "fabric.html, ready-to-wear.html, etc.", "Category listings, filters"],
        ["InstKhaadi", "instakhaadi.html", "Masonry product grid"],
        ["Product Detail", "product-detail.html", "Dynamic product by ?id="],
        ["Shopping Cart", "cart.html", "Items, summary, checkout UI"],
        ["Core Logic", "script.js", "Products, cart, search, filters"],
        ["Automation", "tests/*.py", "32 Selenium tests, Page Object Model"],
        ["Test Reporting", "report_generator.py", "test-dashboard.html"],
    ])
    screenshot_placeholder(doc, "VS Code project explorer — folder structure")

    h2(doc, "5.2 Coding Standards")
    bullets(doc, [
        "HTML: Semantic sections, consistent header/footer, alt text on images",
        "CSS: BEM naming (header__logo), CSS variables in :root",
        "JavaScript: Grouped functions, camelCase, section comments in script.js",
        "Python: PEP 8, Page Object Model, pytest markers (smoke, cart, catalog)",
    ])

    h2(doc, "5.3 GitHub Repository")
    para(doc, "Repository Link: [Insert GitHub Repository URL]")
    screenshot_placeholder(doc, "GitHub repository homepage")
    screenshot_placeholder(doc, "Commit history / branches")

    h2(doc, "5.4 Folder Structure")
    code_block(doc, """Web Code/
├── index.html, fabric.html, cart.html, product-detail.html, ...
├── styles.css, script.js
├── test-dashboard.html, run_tests.py, requirements.txt
├── tests/ (conftest.py, test_*.py, pages/)
├── test-results/results.json
├── documentation/
└── pics/""")
    screenshot_placeholder(doc, "Full folder tree in File Explorer")

    h2(doc, "5.5 Installation Guide")
    add_table(doc, ["Step", "Action"], [
        ["1", 'cd "c:\\Users\\Admin\\Downloads\\Web Code\\Web Code"'],
        ["2", "pip install -r requirements.txt"],
        ["3", "python -m http.server 8000 (optional)"],
        ["4", "pytest  or  python run_tests.py"],
        ["5", "Open test-dashboard.html"],
    ])
    screenshot_placeholder(doc, "Terminal — pip install success")
    screenshot_placeholder(doc, "Terminal — pytest 32 passed")
    screenshot_placeholder(doc, "Browser — site on localhost")
    page_break(doc)

    # ==================== 6. TESTING ====================
    h1(doc, "6. TESTING & QA DOCUMENTATION")

    h2(doc, "6.1 Test Plan")
    h3(doc, "Testing Types")
    add_table(doc, ["Type", "Application"], [
        ["Functional", "Verify FR-1 to FR-12"],
        ["Black Box", "Requirements-based testing"],
        ["Integration", "Cart + localStorage + navigation"],
        ["UI/GUI", "Selenium visible elements"],
        ["Regression", "Re-run pytest after changes"],
        ["Smoke", "pytest -m smoke (13 tests)"],
    ])
    h3(doc, "Testing Tools")
    add_table(doc, ["Tool", "Purpose"], [
        ["Selenium WebDriver", "Browser automation"],
        ["pytest", "Test execution"],
        ["webdriver-manager", "ChromeDriver"],
        ["test-dashboard.html", "Visual report"],
    ])
    screenshot_placeholder(doc, "Test plan overview")

    h2(doc, "6.2 Test Scenarios")
    add_table(doc, ["ID", "Scenario", "Module"], [
        ["TS-1", "Homepage loads with logo and 6 products", "Homepage"],
        ["TS-2", "Header nav links open correct pages", "Navigation"],
        ["TS-7", "Catalog pages render product grids", "Catalog"],
        ["TS-9", "Search returns matching products", "Search"],
        ["TS-15", "Add to Bag updates cart count", "Cart"],
        ["TS-20", "Test dashboard displays all results", "Automation"],
    ])

    h2(doc, "6.3 Test Cases")
    add_table(doc, ["ID", "Module", "Expected", "Status"], [
        ["TC-01", "Homepage", "Title contains Khaadi; logo visible", "Pass"],
        ["TC-02", "Homepage", "Exactly 6 new arrival products", "Pass"],
        ["TC-07", "Product Detail", "product-detail.html?id=1 shows PKR 3,500", "Pass"],
        ["TC-08", "Cart", "Add to Bag → cart count = 1", "Pass"],
        ["TC-11", "Automation", "pytest 32 tests pass; dashboard updated", "Pass"],
    ])
    screenshot_placeholder(doc, "Manual test case spreadsheet")

    h2(doc, "6.4 Test Execution Results")
    add_table(doc, ["Metric", "Value"], [
        ["Total automated tests", "32"],
        ["Framework", "Selenium + pytest"],
        ["Browser", "Chrome (headless)"],
        ["Full run time", "~7 minutes"],
        ["Smoke tests", "13"],
    ])
    add_table(doc, ["Test File", "Tests", "Markers"], [
        ["test_homepage.py", "4", "smoke"],
        ["test_navigation.py", "9", "smoke"],
        ["test_catalog.py", "5", "catalog"],
        ["test_search_filters.py", "4", "catalog"],
        ["test_product_detail.py", "4", "catalog, cart"],
        ["test_cart.py", "6", "cart"],
    ])
    screenshot_placeholder(doc, "pytest terminal — 32 passed")
    screenshot_placeholder(doc, "test-dashboard.html — summary cards")
    screenshot_placeholder(doc, "test-dashboard.html — Cart module")
    screenshot_placeholder(doc, "test-dashboard.html — filter buttons")
    page_break(doc)

    # ==================== 7. BUGS ====================
    h1(doc, "7. BUG REPORTING & TRACKING")

    h2(doc, "7.1 Bug Reports")
    add_table(doc, ["Bug ID", "Description", "Severity", "Status", "Resolution"], [
        ["BUG-1", "ElementClickIntercepted on category tile", "Medium", "Fixed", "safe_click() scroll + JS"],
        ["BUG-2", "ElementClickIntercepted on footer About", "Medium", "Fixed", "safe_click() in tests"],
        ["BUG-3", "localStorage denied on about:blank", "High", "Fixed", "Navigate to index.html first"],
        ["BUG-4", "Cart title CSS uppercase assert fail", "Low", "Fixed", "Case-insensitive textContent"],
        ["BUG-5", "Add to Bag feedback timeout", "Low", "Fixed", "Case-insensitive Added check"],
        ["BUG-6", "[New bugs from manual testing]", "—", "Open", "—"],
    ])
    screenshot_placeholder(doc, "Bug report in JIRA/Trello/Excel")

    h2(doc, "7.2 Bug Lifecycle")
    para(doc, "Open → Assigned → In Progress → Fixed → Retested → Closed (Reopened if regression fails)")
    screenshot_placeholder(doc, "Bug lifecycle flowchart")
    page_break(doc)

    # ==================== 8. AUTOMATION ====================
    h1(doc, "8. AUTOMATION TESTING")

    h2(doc, "8.1 Tools Used")
    add_table(doc, ["Tool", "Version", "Role"], [
        ["Selenium", "4.15+", "Browser automation"],
        ["pytest", "7.4+", "Test runner, fixtures"],
        ["webdriver-manager", "4.0+", "ChromeDriver"],
        ["Python", "3.10+", "Test language"],
    ])

    h2(doc, "8.2 Automated Test Cases (Summary)")
    para(doc, "32 automated tests across 6 files: homepage (4), navigation (9), catalog (5), search/filters (4), product detail (4), cart (6).")
    add_table(doc, ["Test", "File", "Marker"], [
        ["Homepage title and logo", "test_homepage.py", "smoke"],
        ["Header nav (7 links)", "test_navigation.py", "smoke"],
        ["Add to bag updates count", "test_cart.py", "cart"],
        ["Search by name", "test_search_filters.py", "catalog"],
        ["Product detail by ID", "test_product_detail.py", "catalog"],
    ])

    h2(doc, "8.3 Automation Scripts")
    para(doc, "Page Object Model: BasePage, HomePage, CatalogPage, CartPage, ProductDetailPage")
    code_block(doc, """def test_add_to_bag_from_home_updates_count(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()
    home.safe_click(driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0])
    assert home.get_cart_count_text() == "1\"""")
    para(doc, "Commands: pip install -r requirements.txt | pytest | python run_tests.py | pytest -m smoke")
    screenshot_placeholder(doc, "tests/pages/base_page.py in VS Code")
    screenshot_placeholder(doc, "Selenium test in Chrome (HEADLESS=0)")
    screenshot_placeholder(doc, "conftest.py — fixtures")
    screenshot_placeholder(doc, "test-results/results.json")
    page_break(doc)

    # ==================== 9. DEPLOYMENT ====================
    h1(doc, "9. DEPLOYMENT")

    h2(doc, "Hosting Platforms")
    add_table(doc, ["Platform", "Suitable For"], [
        ["Netlify", "Static HTML/CSS/JS — recommended"],
        ["GitHub Pages", "Free hosting from repository"],
        ["Vercel", "Static site deployment"],
    ])

    h2(doc, "Deployment Steps (Netlify)")
    add_table(doc, ["Step", "Action"], [
        ["1", "Push project to GitHub"],
        ["2", "Sign up at netlify.com"],
        ["3", "New site from Git → select repository"],
        ["4", "Build command: leave empty"],
        ["5", "Publish directory: / (root)"],
        ["6", "Deploy and copy live URL"],
    ])
    screenshot_placeholder(doc, "Netlify deploy settings")
    screenshot_placeholder(doc, "Deployed site live homepage")
    para(doc, "Live Application URL: [Insert deployed website link]")
    para(doc, "Test Dashboard: test-dashboard.html (local or hosted after pytest)")

    page_break(doc)

    # ==================== 10–12 ====================
    h1(doc, "10. FINAL PRESENTATION SUMMARY")
    add_table(doc, ["#", "Topic", "Key Points"], [
        ["1", "Project Overview", "Khaadi prototype, 17 pages, static front-end"],
        ["2", "Features Demo", "Browse → detail → cart → search/filter"],
        ["3", "Architecture", "Client-only + Selenium layer"],
        ["4", "Testing", "32 tests, test dashboard demo"],
        ["5", "Future Scope", "Backend, auth, payments, mobile"],
    ])
    screenshot_placeholder(doc, "PowerPoint title slide")
    screenshot_placeholder(doc, "Presentation — architecture slide")
    screenshot_placeholder(doc, "Presentation — testing results slide")
    screenshot_placeholder(doc, "Team presenting / viva")

    h1(doc, "11. CONCLUSION")
    para(doc, "The Khaadi Premium Fashion & Textiles E-Commerce Web Application successfully demonstrates a complete front-end shopping experience with catalog categories, product detail, search/filtering, and localStorage cart. The project includes formal SRS documentation, system design artifacts, 32 Selenium automated tests, and a visual test results dashboard.")
    bullets(doc, [
        "Fully navigable multi-page website aligned with Khaadi branding",
        "Reusable JavaScript product and cart logic",
        "Page Object Model-based test automation",
        "Traceability from FR/US to TC/TS to automated tests",
    ])
    screenshot_placeholder(doc, "Final collage — homepage + cart + dashboard")

    h1(doc, "12. FUTURE ENHANCEMENTS")
    add_table(doc, ["#", "Enhancement", "Description"], [
        ["1", "Backend API", "Node.js/PHP + MySQL"],
        ["2", "User Authentication", "Login, profile, order history"],
        ["3", "Payment Integration", "JazzCash, Stripe, PayPal"],
        ["4", "Admin Dashboard", "Product CRUD, analytics"],
        ["5", "Mobile Application", "React Native or Flutter"],
        ["6", "AI Integration", "Recommendations, chatbot"],
        ["7", "Cloud CI/CD", "GitHub Actions + Selenium"],
    ])
    screenshot_placeholder(doc, "Future roadmap diagram")
    page_break(doc)

    # ==================== APPENDIX ====================
    h1(doc, "APPENDIX")

    h2(doc, "Appendix A – Screenshots Checklist")
    checklist = [
        ("A1", "Title / cover page", "Title Page"),
        ("A2", "Homepage full page", "1.1, 5.1"),
        ("A3", "Fabric catalog", "1.6, 6.2"),
        ("A4", "Product detail", "2.6, 6.3"),
        ("A5", "Shopping cart with items", "1.6, 6.3"),
        ("A6", "Empty cart", "6.3"),
        ("A7", "Search results", "2.6, 6.2"),
        ("A8", "Filters", "6.2"),
        ("A9", "About / Contact", "5.1"),
        ("A10", "Mobile responsive", "4.4"),
        ("A11", "VS Code folder structure", "5.4"),
        ("A12", "GitHub repository", "5.3"),
        ("A13", "Use case diagram", "2.5"),
        ("A14", "System architecture", "4.1"),
        ("A15", "ER diagram", "4.2"),
        ("A16", "Wireframe / mockup", "4.4"),
        ("A17", "UML diagrams", "4.5"),
        ("A18", "JIRA/Trello board", "3.5"),
        ("A19", "Terminal pip install", "5.5"),
        ("A20", "Terminal pytest 32 passed", "6.4"),
        ("A21", "test-dashboard summary", "6.4"),
        ("A22", "test-dashboard test list", "6.4"),
        ("A23", "Selenium Chrome visible", "8.3"),
        ("A24", "Bug report table", "7.1"),
        ("A25", "Netlify deployment", "9"),
        ("A26", "Presentation slides", "10"),
        ("A27", "Team photo / viva", "10"),
    ]
    add_table(doc, ["#", "Screenshot", "Section", "Done"], [[a, b, c, "[ ]"] for a, b, c in checklist])

    h2(doc, "Appendix B – References")
    add_table(doc, ["Type", "Reference"], [
        ["Brand", "https://www.khaadi.com"],
        ["Selenium", "https://www.selenium.dev/documentation/"],
        ["pytest", "https://docs.pytest.org/"],
        ["MDN", "https://developer.mozilla.org"],
        ["Python", "https://www.python.org"],
        ["Netlify", "https://docs.netlify.com"],
    ])

    h2(doc, "Appendix C – Commands")
    code_block(doc, """cd "c:\\Users\\Admin\\Downloads\\Web Code\\Web Code"
pip install -r requirements.txt
pytest
python run_tests.py
pytest -m smoke
start test-dashboard.html""")

    para(doc, "Document Version: 1.0 | Project: Khaadi E-Commerce | Last Updated: [Date]")

    return doc


def main():
    doc = build_document()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUTPUT))
    print(f"Created: {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
