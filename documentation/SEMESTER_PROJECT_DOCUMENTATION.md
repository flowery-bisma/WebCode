# COMPLETE SEMESTER PROJECT DOCUMENTATION

---

## Title Page

### Project Title

**Khaadi — Premium Fashion & Textiles E-Commerce Web Application**

---

### Submitted By

| Member | Role |
|--------|------|
| Member 1 | [Enter Name] – Project Manager |
| Member 2 | [Enter Name] – Business Analyst |
| Member 3 | [Enter Name] – Frontend Developer |
| Member 4 | [Enter Name] – QA Engineer |
| Member 5 | [Enter Name] – UI/UX Designer |

---

### Submitted To

**[Teacher Name]**

### Department

**[Department Name]**

### University

**[University Name]**

### Semester

**[Semester Name]**

### Submission Date

**[Date]**

---

**[Insert Screenshot: Title Page / Cover Page Design]**

---

## Table of Contents

1. [Project Proposal](#1-project-proposal)
2. [Software Requirements Specification (SRS)](#2-software-requirements-specification-srs)
3. [Project Planning](#3-project-planning)
4. [System Design](#4-system-design)
5. [Development Documentation](#5-development-documentation)
6. [Testing & QA Documentation](#6-testing--qa-documentation)
7. [Bug Reporting & Tracking](#7-bug-reporting--tracking)
8. [Automation Testing](#8-automation-testing)
9. [Deployment](#9-deployment)
10. [Final Presentation Summary](#10-final-presentation-summary)
11. [Conclusion](#11-conclusion)
12. [Future Enhancements](#12-future-enhancements)
13. [Appendix](#appendix)

---

## 1. PROJECT PROPOSAL

### 1.1 Project Introduction

This project is a **web-based E-Commerce platform** inspired by **Khaadi**, a premium Pakistani fashion and textiles brand. The system allows users to browse fabrics and ready-to-wear (Pret) collections, view product details, filter and search products, manage a shopping cart, and explore brand information through multiple static web pages.

The application is built as a **client-side web application** using HTML, CSS, and JavaScript, with product data stored in a JavaScript mock database and cart persistence via **localStorage**. A comprehensive **Selenium automation test suite** validates UI behavior, and a **test results dashboard** displays pass/fail status for each automated test on a single page.

**[Insert Screenshot: Project Homepage — index.html]**

---

### 1.2 Problem Statement

Traditional fashion retail websites must provide:

- Clear product categorization (Fabrics, Pret, New In, Sale, InstKhaadi)
- Fast, intuitive navigation across many pages
- Reliable cart functionality without a full backend during prototyping
- Consistent UI/UX aligned with brand identity
- Verifiable quality through repeatable automated testing

Many student and prototype e-commerce sites lack structured testing and documentation. This project addresses that gap by delivering a complete front-end shopping experience **with documented requirements, test cases, Selenium automation, and a visual QA dashboard**.

---

### 1.3 Objectives

| # | Objective |
|---|-----------|
| **Objective 1** | Develop a responsive, multi-page Khaadi-style e-commerce website with product listing, detail views, and shopping cart. |
| **Objective 2** | Implement client-side product management (mock database), search, filters, and localStorage-based cart. |
| **Objective 3** | Design and execute manual and automated test plans using Selenium + pytest (32 automated tests). |
| **Objective 4** | Provide a test results dashboard (`test-dashboard.html`) for one-page visibility of all test outcomes. |
| **Objective 5** | Document the full software lifecycle (SRS, design, development, testing, deployment) for semester submission. |

---

### 1.4 Scope of Project

**In scope:**

- Homepage with hero slider, category tiles, and new arrivals grid
- Category pages: Fabric, Pret (Ready-to-Wear), New In, Sale, InstKhaadi
- Product detail page with size selection and Add to Bag
- Shopping cart (add, remove, order summary)
- Informational pages: About, Contact, Sustainability, Shipping, Returns, Terms, Privacy, Size Guide, Now Happening
- Search and filter (price, color, size) on catalog pages
- Selenium WebDriver automation with pytest
- Automated HTML test report dashboard

**Out of scope (future work):**

- Real user authentication and server-side database
- Live payment gateway integration
- Admin panel for inventory management
- Mobile native application

---

### 1.5 Target Users

| User Type | Description |
|-----------|-------------|
| **Customers** | Browse products, search/filter, add to cart, view policies and contact information. |
| **Admin** | *(Future)* Manage products, orders, and users — not implemented in current static prototype. |
| **Vendors** | *(Future)* Third-party sellers — not in current scope. |
| **QA / Developers** | Run Selenium tests and view `test-dashboard.html` for quality assurance. |

**[Insert Screenshot: Target user browsing catalog — fabric.html]**

---

### 1.6 Proposed Features

| Feature | Status | Description |
|---------|--------|-------------|
| User Authentication | Planned (Future) | Login/registration not in current static build |
| Product Management | Implemented (Client-side) | Mock `products` array in `script.js` |
| Product Catalog & Categories | Implemented | Fabric, Pret, New In, Sale, InstKhaadi |
| Shopping Cart | Implemented | localStorage + cart.html |
| Search & Filters | Implemented | Search bar, price slider, color, size filters |
| Product Detail Page | Implemented | Dynamic load via `?id=` query parameter |
| Order Management | Partial | Cart summary; checkout UI placeholder |
| Payment Integration | Future | Proceed to Checkout button (UI only) |
| Test Results Dashboard | Implemented | `test-dashboard.html` |
| Automation Testing | Implemented | 32 Selenium tests via pytest |

**[Insert Screenshot: Shopping cart page — cart.html]**

---

### 1.7 Technologies Used

| Layer | Technology |
|-------|------------|
| **Frontend** | HTML5, CSS3, JavaScript (Vanilla) |
| **Backend** | None (static site; mock data in JavaScript) |
| **Database** | None (localStorage for cart; in-memory product array) |
| **Automation** | Selenium 4, pytest, webdriver-manager, Python 3.10+ |
| **Browser** | Google Chrome (headless or visible) |
| **Tools** | VS Code / Cursor, GitHub, pytest, Chrome DevTools |
| **Documentation** | Markdown, COMMANDS.txt |

| Tool | Purpose |
|------|---------|
| GitHub | Version control and repository hosting |
| JIRA / Trello | *(Optional)* Sprint and task tracking |
| VS Code | Development IDE |
| pytest | Test runner |
| Selenium | Browser automation |

---

### 1.8 Team Roles

| Member | Role | Responsibilities |
|--------|------|------------------|
| Member 1 | Project Manager | Planning, timeline, milestone tracking, documentation coordination |
| Member 2 | Business Analyst | SRS, user stories, functional/non-functional requirements |
| Member 3 | Developer | HTML/CSS/JS implementation, `script.js` logic, page integration |
| Member 4 | QA Engineer | Test plan, test cases, Selenium scripts, bug reporting, dashboard |
| Member 5 | UI/UX Designer | Wireframes, mockups, Khaadi brand styling, responsive layout |

**[Insert Screenshot: Team working / project planning board]**

---

## 2. SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

### 2.1 Introduction

#### Purpose

This SRS defines the functional and non-functional requirements for the **Khaadi E-Commerce Web Application** and its **Selenium-based quality assurance** module. It serves as a contract between stakeholders and the development team for semester project delivery.

#### Scope

The software provides:

- Public-facing web pages for product discovery and cart management
- Client-side rendering of products from a mock catalog
- Automated browser tests covering navigation, catalog, cart, and product detail flows
- A generated dashboard reporting per-test pass/fail results

#### Definitions

| Term | Definition |
|------|------------|
| **Pret** | Ready-to-wear clothing category |
| **InstKhaadi** | Social-style product showcase (masonry grid) |
| **SRS** | Software Requirements Specification |
| **FR** | Functional Requirement |
| **NFR** | Non-Functional Requirement |
| **Selenium** | Browser automation framework |
| **pytest** | Python testing framework |
| **localStorage** | Browser API for persisting cart data locally |

---

### 2.2 Overall Description

#### Product Perspective

The system is a **standalone static website** opened via HTTP (local server during development/testing). `script.js` initializes pages on `DOMContentLoaded`, renders product grids by category, handles cart operations, search, and filters. Selenium tests launch Chrome, navigate pages, and assert UI state.

**[Insert Screenshot: High-level system context diagram]**

#### Product Features

- Homepage hero slider and category navigation
- Multi-page catalog with product cards
- Product detail with size buttons and Add to Bag
- Shopping bag with remove and order summary
- Search and filter on Fabric page
- Footer links to policies and About
- Automation test suite and results dashboard

#### User Classes

| Class | Access |
|-------|--------|
| **Customer (Guest)** | Full browse and cart (no login required) |
| **Admin** | Future enhancement |
| **Staff / QA** | Run `pytest`, view test dashboard |

#### Operating Environment

| Environment | Specification |
|-------------|---------------|
| OS | Windows 10/11 (primary); cross-platform via Python |
| Browsers | Chrome (latest), Edge, Firefox (manual testing) |
| Test runtime | Python 3.10+, Chrome + ChromeDriver (auto-managed) |
| Server | Python `http.server` (started automatically by pytest fixtures) |

---

### 2.3 Functional Requirements

| ID | Requirement |
|----|-------------|
| **FR-1** | User shall view homepage with hero slider, categories, and new arrivals (6 products). |
| **FR-2** | User shall navigate via header links: Home, Fabric, Pret, New In, Sale, InstKhaadi, Now Happening. |
| **FR-3** | User shall open product detail page via product card with `?id=` parameter. |
| **FR-4** | User shall add products to cart from grid or detail page; cart count shall update in header. |
| **FR-5** | User shall view cart page with items, quantities, subtotal, and empty state message. |
| **FR-6** | User shall remove items from cart; cart shall refresh dynamically. |
| **FR-7** | User shall search products by name/description on Fabric page. |
| **FR-8** | User shall filter products by price range, color, and size on Fabric page. |
| **FR-9** | User shall select size on product detail page (visual active state). |
| **FR-10** | System shall persist cart in localStorage across page reloads. |
| **FR-11** | QA shall run automated Selenium tests and view results on `test-dashboard.html`. |
| **FR-12** | User shall access informational pages: About, Contact, Shipping, Returns, Terms, Privacy, Size Guide, Sustainability. |

**[Insert Screenshot: Functional flow — browse to cart]**

---

### 2.4 Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| **NFR-1** | Pages should load within 3 seconds on local HTTP server. |
| **NFR-2** | UI shall follow consistent Khaadi branding (black, white, accent red `#c41e3a`). |
| **NFR-3** | Layout shall be readable on desktop viewport (1920×1080 test default). |
| **NFR-4** | Cart data shall persist in localStorage without server round-trip. |
| **NFR-5** | Automated test suite shall complete with documented pass/fail per test case. |
| **NFR-6** | Code shall be organized in modular HTML pages and shared `styles.css` / `script.js`. |
| **NFR-7** | Test dashboard shall display all tests grouped by module on one page. |

---

### 2.5 Use Case Diagram

The use case diagram below models all major interactions with the **Khaadi E-Commerce Web Application**, including customer shopping flows and QA automation.

#### Actors

| Actor | Description |
|-------|-------------|
| **Customer (Guest)** | End user who browses products, manages cart, and reads site content (no login required). |
| **QA Engineer** | Tester who runs Selenium automation and reviews the test dashboard. |
| **Admin** | *(Future)* Manages products and orders — shown as optional actor. |

#### Use Case Diagram (UML)

```mermaid
usecaseDiagram
    actor "Customer (Guest)" as Customer
    actor "QA Engineer" as QA
    actor "Admin (Future)" as Admin

    rectangle "Khaadi E-Commerce Web Application" {
        Customer --> (Browse Homepage)
        Customer --> (Navigate Site Menu)
        Customer --> (View Product Catalog)
        Customer --> (View Product Detail)
        Customer --> (Select Product Size)
        Customer --> (Search Products)
        Customer --> (Filter Products)
        Customer --> (Add to Bag)
        Customer --> (View Shopping Cart)
        Customer --> (Remove from Cart)
        Customer --> (View Order Summary)
        Customer --> (Read Info Pages)
        Customer --> (View InstKhaadi Feed)
        QA --> (Run Selenium Tests)
        QA --> (View Test Dashboard)
        Admin --> (Manage Products)
    }
```

> **How to view:** Open `documentation/diagrams/use-case-diagram.html` in Chrome/Edge (recommended for screenshot). The HTML file includes a use-case reference table below the diagram.

**[Insert Screenshot: Exported Use Case Diagram — paste screenshot from use-case-diagram.html]**

#### Use Case Summary Table

| Use Case ID | Use Case Name | Actor | Related Page(s) |
|-------------|---------------|-------|-----------------|
| UC-01 | Browse Homepage | Customer | `index.html` |
| UC-02 | Navigate Site Menu | Customer | All pages (header nav) |
| UC-03 | View Product Catalog | Customer | `fabric.html`, `ready-to-wear.html`, `new-in.html`, `sale.html` |
| UC-04 | View Product Detail | Customer | `product-detail.html?id=` |
| UC-05 | Select Product Size | Customer | `product-detail.html` |
| UC-06 | Search Products | Customer | `fabric.html` (search bar) |
| UC-07 | Filter Products | Customer | `fabric.html` (price, color, size) |
| UC-08 | Add to Bag | Customer | Homepage, catalog, product detail |
| UC-09 | View Shopping Cart | Customer | `cart.html` |
| UC-10 | Remove from Cart | Customer | `cart.html` |
| UC-11 | View Order Summary | Customer | `cart.html` |
| UC-12 | Read Informational Pages | Customer | `about.html`, `contact.html`, `shipping.html`, etc. |
| UC-13 | View InstKhaadi Feed | Customer | `instakhaadi.html` |
| UC-14 | Run Selenium Tests | QA Engineer | `pytest` / `run_tests.py` |
| UC-15 | View Test Dashboard | QA Engineer | `test-dashboard.html` |
| UC-16 | Manage Products | Admin (Future) | Not implemented |

#### Simplified Customer Flow Diagram

```mermaid
flowchart LR
    A([Customer]) --> B[Browse Homepage]
    B --> C[Select Category]
    C --> D[View Catalog]
    D --> E{Action?}
    E -->|Search| F[Search Products]
    E -->|Filter| G[Filter Products]
    E -->|Open| H[Product Detail]
    F --> D
    G --> D
    H --> I[Add to Bag]
    I --> J[View Cart]
    J --> K{Remove item?}
    K -->|Yes| L[Remove from Cart]
    L --> J
    K -->|No| M[View Order Summary]
```

**[Insert Screenshot: Customer flow diagram export]**

---

### 2.6 Use Case Descriptions

#### Use Case: Add Product to Cart

| Field | Description |
|-------|-------------|
| **Use Case ID** | UC-01 |
| **Actor** | Customer |
| **Preconditions** | User is on homepage or catalog page; products are rendered |
| **Main Flow** | 1. User clicks **Add to Bag** on product card<br>2. System adds product ID to localStorage cart<br>3. Cart count badge updates in header<br>4. Button shows "Added!" feedback |
| **Alternate Flow** | User opens product detail → selects size → clicks Add to Bag |
| **Postconditions** | Cart contains product; count visible on cart icon |

**[Insert Screenshot: Add to Bag button and cart count]**

---

#### Use Case: Search Products

| Field | Description |
|-------|-------------|
| **Use Case ID** | UC-02 |
| **Actor** | Customer |
| **Preconditions** | User is on Fabric page |
| **Main Flow** | 1. User enters search text<br>2. User clicks Search<br>3. System filters mock database by name/description<br>4. Grid updates with matching products |
| **Postconditions** | Product grid shows results or "No products found" |

**[Insert Screenshot: Search bar on fabric.html]**

---

#### Use Case: Run Automation Tests

| Field | Description |
|-------|-------------|
| **Use Case ID** | UC-03 |
| **Actor** | QA Engineer |
| **Preconditions** | Python, pytest, Selenium, Chrome installed |
| **Main Flow** | 1. Run `pytest` or `python run_tests.py`<br>2. Local server starts; Chrome runs tests<br>3. Results written to `test-results/results.json`<br>4. `test-dashboard.html` regenerated<br>5. QA opens dashboard to review results |
| **Postconditions** | All test statuses recorded with pass/fail and duration |

**[Insert Screenshot: test-dashboard.html summary view]**

---

### 2.7 User Stories

| ID | User Story |
|----|------------|
| **US-1** | As a customer, I want to browse products by category so that I can find fabrics and pret wear easily. |
| **US-2** | As a customer, I want to add items to my bag so that I can purchase multiple products. |
| **US-3** | As a customer, I want to view product details and sizes so that I can make an informed choice. |
| **US-4** | As a customer, I want to search and filter products so that I can narrow down options quickly. |
| **US-5** | As a customer, I want to read shipping and return policies so that I trust the brand. |
| **US-6** | As a QA engineer, I want automated Selenium tests so that regressions are caught after changes. |
| **US-7** | As a QA engineer, I want a single-page test dashboard so that I can present results to the instructor. |

---

## 3. PROJECT PLANNING

### 3.1 Work Breakdown Structure (WBS)

```
Khaadi E-Commerce Project
├── 1. Requirement Gathering
│   ├── Stakeholder interviews
│   ├── SRS documentation
│   └── User stories
├── 2. Design
│   ├── Wireframes & mockups
│   ├── Page structure (17 HTML pages)
│   └── CSS design system (variables, components)
├── 3. Development
│   ├── HTML page implementation
│   ├── script.js (products, cart, filters, search)
│   └── Responsive styling
├── 4. Testing
│   ├── Manual test cases
│   ├── Selenium automation (32 tests)
│   └── Test dashboard
├── 5. Deployment
│   ├── Static hosting setup
│   └── Live URL configuration
└── 6. Documentation & Presentation
    ├── Semester documentation
    └── Final demo
```

**[Insert Screenshot: WBS diagram or Gantt chart]**

---

### 3.2 Project Timeline

| Task | Start Date | End Date |
|------|------------|----------|
| Requirement Gathering | [Date] | [Date] |
| SRS & Planning | [Date] | [Date] |
| UI/UX Design | [Date] | [Date] |
| Frontend Development | [Date] | [Date] |
| Manual Testing | [Date] | [Date] |
| Selenium Automation | [Date] | [Date] |
| Test Dashboard | [Date] | [Date] |
| Documentation | [Date] | [Date] |
| Deployment | [Date] | [Date] |
| Final Presentation | [Date] | [Date] |

---

### 3.3 Milestones

| Milestone | Deadline |
|-----------|----------|
| Project Proposal Submission | [Date] |
| SRS Completion | [Date] |
| Frontend Pages Complete | [Date] |
| Cart & Product Detail Complete | [Date] |
| Selenium Tests (32) Passing | [Date] |
| Test Dashboard Complete | [Date] |
| Final Documentation Submission | [Date] |
| Viva / Presentation | [Date] |

---

### 3.4 Risk Management

| Risk | Impact | Solution |
|------|--------|----------|
| Delay in development | High | WBS milestones; divide pages among team members |
| Bugs in cart/localStorage | Medium | Continuous manual + Selenium testing |
| Selenium click intercepted failures | Medium | `safe_click()` helper; scroll into view |
| Chrome/driver version mismatch | Medium | `webdriver-manager` auto-downloads driver |
| No backend for real orders | Low | Document as prototype; plan future API |
| Long test run time (~7 min) | Low | Use `pytest -m smoke` for quick checks |

---

### 3.5 JIRA/Trello Management

Describe sprint planning and boards used for:

- **Backlog:** User stories (US-1 to US-7)
- **To Do:** Page implementation tasks
- **In Progress:** Active development/testing
- **Done:** Completed modules with linked commits

**[Insert Screenshot: JIRA or Trello board with project tasks]**

**[Insert Screenshot: Sample sprint backlog / issue ticket]**

---

## 4. SYSTEM DESIGN

### 4.1 System Architecture

The application follows a **client-only architecture**:

```
┌─────────────────────────────────────────────────────────┐
│                     User Browser                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐  │
│  │ HTML Pages  │  │  styles.css │  │    script.js    │  │
│  │ (17 pages)  │  │  (UI theme) │  │ (logic + mock   │  │
│  │             │  │             │  │  product DB)    │  │
│  └──────┬──────┘  └─────────────┘  └────────┬────────┘  │
│         │                                    │           │
│         └────────────────┬───────────────────┘           │
│                          ▼                               │
│                   localStorage (cart)                    │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│              Automation Layer (pytest + Selenium)        │
│  ┌──────────┐   ┌────────────┐   ┌──────────────────┐   │
│  │  pytest  │──▶│  Chrome    │──▶│  Local HTTP      │   │
│  │  runner  │   │  WebDriver │   │  Server (fixture)│   │
│  └────┬─────┘   └────────────┘   └──────────────────┘   │
│       │                                                  │
│       ▼                                                  │
│  test-dashboard.html  +  test-results/results.json       │
└─────────────────────────────────────────────────────────┘
```

**[Insert Screenshot: System architecture diagram — draw.io / Lucidchart export]**

---

### 4.2 Database Design (ERD)

*Current implementation uses client-side data. Below is the **logical model** for future backend integration.*

**[Insert Screenshot/Diagram: ER Diagram — Users, Products, Categories, Cart, Orders]**

---

### 4.3 Database Tables (Logical / Future Backend)

#### Products Table

| Field | Type | Description |
|-------|------|-------------|
| product_id | INT | Primary key |
| name | VARCHAR(255) | Product name |
| category | VARCHAR(50) | fabric, ready-to-wear, new-in, sale, instakhaadi |
| price | DECIMAL(10,2) | Current price (PKR) |
| original_price | DECIMAL(10,2) | Original price for discounts |
| image_url | VARCHAR(500) | Image path |
| description | TEXT | Product description |
| color | VARCHAR(50) | Filter tag |
| is_new | BOOLEAN | New arrival flag |
| is_on_sale | BOOLEAN | Sale flag |

#### Cart Items Table (Future — currently localStorage)

| Field | Type | Description |
|-------|------|-------------|
| cart_item_id | INT | Primary key |
| user_id | INT | Foreign key to users |
| product_id | INT | Foreign key to products |
| quantity | INT | Item quantity |
| added_at | DATETIME | Timestamp |

#### Users Table (Future)

| Field | Type |
|-------|------|
| user_id | INT |
| username | VARCHAR(100) |
| email | VARCHAR(255) |
| password_hash | VARCHAR(255) |

**Current mock data:** 16+ products defined in `script.js` `products` array.

---

### 4.4 UI/UX Design

#### Wireframes

**[Insert Screenshot: Wireframe — Homepage]**

**[Insert Screenshot: Wireframe — Product listing page]**

**[Insert Screenshot: Wireframe — Product detail page]**

**[Insert Screenshot: Wireframe — Cart page]**

#### Mockups

**[Insert Screenshot: Mockup — Homepage hero and categories]**

**[Insert Screenshot: Mockup — Fabric catalog with filters]**

**[Insert Screenshot: Mockup — Mobile responsive view]**

#### Design System

| Element | Value |
|---------|-------|
| Primary font | System sans-serif stack |
| Accent color | `#c41e3a` (Khaadi red) |
| Header | Fixed black bar, uppercase logo |
| Components | Product cards, buttons, filters, masonry grid |

---

### 4.5 UML Diagrams

#### Class Diagram (Logical — JavaScript Model)

**[Insert Screenshot/Diagram: Class Diagram — Product, Cart, PageRenderer]**

*Classes: Product, CartManager, ProductRenderer, FilterEngine, SearchEngine*

---

#### Activity Diagram — Add to Cart Flow

**[Insert Screenshot/Diagram: Activity Diagram — Add to Cart]**

---

#### Sequence Diagram — Load Product Detail

**[Insert Screenshot/Diagram: Sequence Diagram — User → Browser → script.js → DOM]**

---

#### State Transition Diagram — Cart Item

**[Insert Screenshot/Diagram: State Diagram — Empty → Items Added → Item Removed → Empty]**

---

## 5. DEVELOPMENT DOCUMENTATION

### 5.1 Modules Implemented

| Module | File(s) | Description |
|--------|---------|-------------|
| **Homepage** | `index.html` | Hero slider, categories, new arrivals grid |
| **Catalog** | `fabric.html`, `ready-to-wear.html`, `new-in.html`, `sale.html` | Category listings with filters/search |
| **InstKhaadi** | `instakhaadi.html` | Masonry-style product grid |
| **Product Detail** | `product-detail.html` | Dynamic product by `?id=` |
| **Shopping Cart** | `cart.html` | Cart items, summary, checkout button |
| **Content Pages** | `about.html`, `contact.html`, `sustainability.html`, etc. | Brand and policy information |
| **Core Logic** | `script.js` | Products DB, cart, render, search, filters |
| **Styling** | `styles.css` | Global design system and components |
| **Automation** | `tests/*.py`, `tests/pages/` | 32 Selenium tests, Page Object Model |
| **Test Reporting** | `tests/report_generator.py`, `test-dashboard.html` | JSON + HTML dashboard |

**[Insert Screenshot: VS Code project explorer showing folder structure]**

---

### 5.2 Coding Standards

- **HTML:** Semantic sections, consistent `header` / `footer`, accessible alt text on images
- **CSS:** BEM-style naming (`header__logo`, `product-card__name`), CSS variables in `:root`
- **JavaScript:** Functions grouped by concern (utilities, rendering, cart, init); camelCase naming
- **Python tests:** PEP 8, Page Object Model, pytest markers (`smoke`, `cart`, `catalog`)
- **Comments:** Section headers in `script.js` for maintainability

---

### 5.3 GitHub Repository

**Repository Link:** [Insert GitHub Repository URL]

**[Insert Screenshot: GitHub repository homepage]**

**[Insert Screenshot: Commit history / branches]**

---

### 5.4 Folder Structure

```
Web Code/
│
├── index.html                 # Homepage
├── fabric.html                # Fabric catalog
├── ready-to-wear.html         # Pret catalog
├── new-in.html                # New arrivals
├── sale.html                  # Sale items
├── instakhaadi.html           # InstKhaadi masonry
├── product-detail.html        # Product details
├── cart.html                  # Shopping bag
├── about.html, contact.html, sustainability.html
├── shipping.html, returns.html, terms.html
├── privacy-policy.html, size-guide.html, now-happening.html
├── styles.css                 # Global styles
├── script.js                  # Application logic
├── test-dashboard.html        # Selenium results UI (auto-generated)
├── run_tests.py               # Run tests + open dashboard
├── requirements.txt           # Python dependencies
├── pytest.ini                 # pytest configuration
├── COMMANDS.txt               # Install & run commands
│
├── test-results/
│   └── results.json           # Latest test run JSON
│
├── tests/
│   ├── conftest.py            # Fixtures, server, report hooks
│   ├── report_generator.py    # Dashboard builder
│   ├── dashboard_template.html
│   ├── test_homepage.py
│   ├── test_navigation.py
│   ├── test_cart.py
│   ├── test_catalog.py
│   ├── test_product_detail.py
│   ├── test_search_filters.py
│   └── pages/                 # Page Object Model
│       ├── base_page.py
│       ├── home_page.py
│       ├── catalog_page.py
│       ├── cart_page.py
│       └── product_detail_page.py
│
├── documentation/
│   └── SEMESTER_PROJECT_DOCUMENTATION.md
│
└── pics/                      # Product and banner images
```

**[Insert Screenshot: Full folder tree in File Explorer]**

---

### 5.5 Installation Guide

#### Prerequisites

1. Install **Python 3.10+** from https://www.python.org/downloads/
2. Install **Google Chrome** from https://www.google.com/chrome/

#### Steps

| Step | Action |
|------|--------|
| 1 | Open terminal in project folder: `cd "c:\Users\Admin\Downloads\Web Code\Web Code"` |
| 2 | Install dependencies: `pip install -r requirements.txt` |
| 3 | Run website locally (optional): `python -m http.server 8000` → open `http://localhost:8000` |
| 4 | Run tests: `pytest` or `python run_tests.py` |
| 5 | View dashboard: open `test-dashboard.html` |

**[Insert Screenshot: Terminal — pip install success]**

**[Insert Screenshot: Terminal — pytest all passed]**

**[Insert Screenshot: Browser — site running on localhost]**

*See `COMMANDS.txt` for full command reference.*

---

## 6. TESTING & QA DOCUMENTATION

### 6.1 Test Plan

#### Testing Scope

| In Scope | Out of Scope |
|----------|--------------|
| Homepage, navigation, footer links | Real payment processing |
| All catalog pages and InstKhaadi | Server-side API testing |
| Product detail and size selection | Load testing / stress testing |
| Cart add/remove/count | Email/SMS notifications |
| Search and filters (Fabric) | Cross-browser CI matrix (future) |
| 32 Selenium automated tests | Manual security penetration testing |

#### Testing Types

| Type | Application |
|------|-------------|
| **Functional Testing** | Verify features match FR-1 to FR-12 |
| **Black Box Testing** | Tests based on requirements, no code inspection |
| **Integration Testing** | Cart + localStorage + navigation across pages |
| **UI / GUI Testing** | Selenium verifies visible elements and flows |
| **Regression Testing** | Re-run `pytest` after code changes |
| **Smoke Testing** | `pytest -m smoke` — critical paths only |

#### Testing Tools

| Tool | Purpose |
|------|---------|
| **Selenium WebDriver** | Browser automation |
| **pytest** | Test execution and reporting |
| **webdriver-manager** | ChromeDriver management |
| **test-dashboard.html** | Visual test report |
| **Chrome DevTools** | Manual debugging |

**[Insert Screenshot: Test plan overview slide or document cover]**

---

### 6.2 Test Scenarios

| Scenario ID | Scenario | Module |
|-------------|----------|--------|
| **TS-1** | Verify homepage loads with logo, title, and 6 new arrival products | Homepage |
| **TS-2** | Verify all header navigation links open correct pages | Navigation |
| **TS-3** | Verify logo click returns to homepage | Navigation |
| **TS-4** | Verify footer About link opens about page | Navigation |
| **TS-5** | Verify category tile navigates to Fabric page | Homepage |
| **TS-6** | Verify hero slider dot changes active slide | Homepage |
| **TS-7** | Verify catalog pages render product grids | Catalog |
| **TS-8** | Verify InstKhaadi masonry grid renders | Catalog |
| **TS-9** | Verify search returns matching products | Search |
| **TS-10** | Verify search with no match shows message | Search |
| **TS-11** | Verify price/color filters reduce results | Filters |
| **TS-12** | Verify product detail loads correct product by ID | Product Detail |
| **TS-13** | Verify size button selection toggles active state | Product Detail |
| **TS-14** | Verify product card click opens detail page | Product Detail |
| **TS-15** | Verify Add to Bag updates cart count | Cart |
| **TS-16** | Verify empty cart shows empty message | Cart |
| **TS-17** | Verify cart lists added items | Cart |
| **TS-18** | Verify remove item clears cart | Cart |
| **TS-19** | Verify cart icon navigates to cart page | Cart |
| **TS-20** | Verify test dashboard displays all results | Automation |

---

### 6.3 Test Cases (Sample — Manual + Automated)

| Test Case ID | Module | Test Steps | Expected Result | Actual Result | Status |
|--------------|--------|------------|-----------------|---------------|--------|
| **TC-01** | Homepage | Open `index.html` | Title contains "Khaadi"; logo visible | As expected | Pass |
| **TC-02** | Homepage | Count product cards in new arrivals | Exactly 6 products | As expected | Pass |
| **TC-03** | Navigation | Click each header nav link | Correct page URL and title | As expected | Pass |
| **TC-04** | Catalog | Open `fabric.html` | Products grid populated | As expected | Pass |
| **TC-05** | Search | Search "Linen" on Fabric page | Linen products displayed | As expected | Pass |
| **TC-06** | Filters | Set max price to 1000 | Fewer or equal products shown | As expected | Pass |
| **TC-07** | Product Detail | Open `product-detail.html?id=1` | Name, price PKR 3,500 shown | As expected | Pass |
| **TC-08** | Cart | Click Add to Bag on homepage | Cart count = 1 | As expected | Pass |
| **TC-09** | Cart | Open cart with no items | "Your cart is empty" message | As expected | Pass |
| **TC-10** | Cart | Remove item from cart | Cart returns to empty state | As expected | Pass |
| **TC-11** | Automation | Run `pytest` (32 tests) | All tests pass; dashboard updated | As expected | Pass |
| **TC-12** | Dashboard | Open `test-dashboard.html` | Summary + per-test rows visible | As expected | Pass |

**[Insert Screenshot: Manual test case spreadsheet]**

---

### 6.4 Test Execution Results

#### Automated Test Summary

| Metric | Value |
|--------|-------|
| Total automated tests | 32 |
| Test files | 6 |
| Framework | Selenium + pytest |
| Browser | Chrome (headless) |
| Average full run time | ~7 minutes |
| Smoke tests (`pytest -m smoke`) | 13 tests |

#### Test Modules

| Module File | Tests | Markers |
|-------------|-------|---------|
| `test_homepage.py` | 4 | smoke |
| `test_navigation.py` | 9 | smoke |
| `test_catalog.py` | 5 | catalog |
| `test_search_filters.py` | 4 | catalog |
| `test_product_detail.py` | 4 | catalog, cart |
| `test_cart.py` | 6 | cart |

**[Insert Screenshot: pytest terminal output — 32 passed]**

**[Insert Screenshot: test-dashboard.html — summary cards]**

**[Insert Screenshot: test-dashboard.html — failed test error (if demonstrating bug fix)]**

**[Insert Screenshot: test-dashboard.html — Cart module expanded]**

**[Insert Screenshot: test-dashboard.html — filter buttons (All/Passed/Failed)]**

---

## 7. BUG REPORTING & TRACKING

### 7.1 Bug Reports

| Bug ID | Description | Severity | Priority | Status | Resolution |
|--------|-------------|----------|----------|--------|------------|
| **BUG-1** | `ElementClickInterceptedException` on category tile click | Medium | High | Fixed | Added `safe_click()` with scroll + JS fallback |
| **BUG-2** | `ElementClickInterceptedException` on footer About link | Medium | High | Fixed | Added `safe_click()` in navigation tests |
| **BUG-3** | `localStorage` access denied on `about:blank` in cart fixture | High | High | Fixed | Navigate to `base_url/index.html` before clearing cart |
| **BUG-4** | Cart title assertion failed (CSS uppercase) | Low | Medium | Fixed | Use `textContent` / case-insensitive assert |
| **BUG-5** | Add to Bag feedback timeout ("Added!" vs "ADDED!") | Low | Medium | Fixed | Case-insensitive check on button text |
| **BUG-6** | [Add any new bugs found during manual testing] | — | — | Open | — |

**[Insert Screenshot: Bug report in JIRA/Trello/Excel]**

---

### 7.2 Bug Lifecycle

```
Open → Assigned → In Progress → Fixed → Retested → Closed
                      ↓
                  Reopened (if regression fails)
```

**[Insert Screenshot: Bug lifecycle flowchart]**

---

## 8. AUTOMATION TESTING

### 8.1 Tool Used

| Tool | Version | Role |
|------|---------|------|
| **Selenium** | 4.15+ | Browser automation (click, navigate, assert) |
| **pytest** | 7.4+ | Test runner, fixtures, markers |
| **webdriver-manager** | 4.0+ | Auto-download ChromeDriver |
| **Python** | 3.10+ | Test language |

*Cypress listed as alternative; project uses **Selenium** per course requirements.*

---

### 8.2 Automated Test Cases

| Automated Test | File | Tool | Marker |
|----------------|------|------|--------|
| Homepage title and logo | `test_homepage.py` | Selenium | smoke |
| New arrivals grid (6 products) | `test_homepage.py` | Selenium | smoke |
| Hero slider dot | `test_homepage.py` | Selenium | smoke |
| Category tile → Fabric | `test_homepage.py` | Selenium | smoke |
| Header nav (7 links) | `test_navigation.py` | Selenium | smoke |
| Logo → home | `test_navigation.py` | Selenium | smoke |
| Footer About link | `test_navigation.py` | Selenium | smoke |
| Catalog pages render products | `test_catalog.py` | Selenium | catalog |
| InstKhaadi masonry grid | `test_catalog.py` | Selenium | catalog |
| Search by name | `test_search_filters.py` | Selenium | catalog |
| Search no results | `test_search_filters.py` | Selenium | catalog |
| Price filter | `test_search_filters.py` | Selenium | catalog |
| Color filter (linen) | `test_search_filters.py` | Selenium | catalog |
| Product detail by ID | `test_product_detail.py` | Selenium | catalog |
| Size selection | `test_product_detail.py` | Selenium | catalog |
| Card → detail navigation | `test_product_detail.py` | Selenium | catalog |
| Add to bag from detail | `test_product_detail.py` | Selenium | cart |
| Empty cart message | `test_cart.py` | Selenium | cart |
| Add to bag updates count | `test_cart.py` | Selenium | cart |
| Add feedback | `test_cart.py` | Selenium | cart |
| Cart lists item | `test_cart.py` | Selenium | cart |
| Remove item | `test_cart.py` | Selenium | cart |
| Cart icon navigation | `test_cart.py` | Selenium | cart |

---

### 8.3 Automation Scripts

#### Page Object Model Structure

Tests use the **Page Object Model** pattern for maintainability:

- `BasePage` — navigation, cart icon, `safe_click()`
- `HomePage` — hero, new arrivals
- `CatalogPage` — search, filters
- `CartPage` — cart items, remove
- `ProductDetailPage` — product info, add to bag

#### Sample Script Explanation

```python
# tests/test_cart.py (excerpt)
def test_add_to_bag_from_home_updates_count(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()
    add_btn = driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0]
    home.safe_click(add_btn)
    assert home.get_cart_count_text() == "1"
```

| Step | Action |
|------|--------|
| 1 | Open homepage via local HTTP server |
| 2 | Wait for product grid to render |
| 3 | Click first **Add to Bag** button |
| 4 | Assert cart badge shows **1** |

#### Run Commands

```
pip install -r requirements.txt
pytest
python run_tests.py
pytest -m smoke
```

**[Insert Screenshot: tests/pages/base_page.py in VS Code]**

**[Insert Screenshot: Selenium test running in Chrome (HEADLESS=0)]**

**[Insert Screenshot: conftest.py — server and driver fixtures]**

**[Insert Screenshot: test-results/results.json sample]**

---

## 9. DEPLOYMENT

### Hosting Platform (Options)

| Platform | Suitable For |
|----------|--------------|
| **Netlify** | Static HTML/CSS/JS — recommended |
| **Vercel** | Static site deployment |
| **GitHub Pages** | Free hosting from repository |
| **Render / Railway** | If backend added later |

### Deployment Steps (Static Site — e.g. Netlify)

| Step | Action |
|------|--------|
| 1 | Push project to GitHub repository |
| 2 | Sign up at https://www.netlify.com |
| 3 | **New site from Git** → select repository |
| 4 | Build command: *(leave empty for static)* |
| 5 | Publish directory: `/` (project root) |
| 6 | Deploy → copy live URL |

*Note: Selenium tests run locally or in CI; `test-dashboard.html` can be included in repo after running `pytest`.*

**[Insert Screenshot: Netlify deploy settings]**

**[Insert Screenshot: Deployed site live homepage]**

### Deployment Link

**Live Application URL:** [Insert deployed website link]

**Test Dashboard URL:** [Insert link if hosted, or note "local file: test-dashboard.html"]

---

## 10. FINAL PRESENTATION SUMMARY

### Presentation Topics (Slide Outline)

| # | Topic | Key Points |
|---|-------|------------|
| 1 | **Project Overview** | Khaadi e-commerce prototype, static front-end, 17 pages |
| 2 | **Problem & Objectives** | Retail UX + automated QA |
| 3 | **Features Demo** | Browse → detail → cart → search/filter |
| 4 | **Architecture** | Client-only + Selenium layer diagram |
| 5 | **Technologies** | HTML, CSS, JS, Python, Selenium, pytest |
| 6 | **SRS Highlights** | FR/NFR summary table |
| 7 | **Design** | Wireframes, ERD (future), UI screenshots |
| 8 | **Development** | Folder structure, `script.js` modules |
| 9 | **Testing** | 32 automated tests, test dashboard demo |
| 10 | **Bugs & Fixes** | Click interception, localStorage fixes |
| 11 | **Challenges** | Headless timing, CSS text transforms, static data limits |
| 12 | **Future Scope** | Backend, auth, payments, mobile app |
| 13 | **Q&A** | Team roles and live demo |

**[Insert Screenshot: PowerPoint title slide]**

**[Insert Screenshot: Presentation — architecture slide]**

**[Insert Screenshot: Presentation — testing results slide]**

**[Insert Screenshot: Team presenting / viva]**

---

## 11. CONCLUSION

The **Khaadi Premium Fashion & Textiles E-Commerce Web Application** successfully demonstrates a complete front-end shopping experience with multiple catalog categories, product detail views, search and filtering, and a functional shopping cart using **localStorage**. The project meets semester requirements by including formal **SRS documentation**, **system design** artifacts, **structured test plans**, and **32 Selenium automated tests** with a **visual test results dashboard**.

Key achievements:

- Fully navigable multi-page website aligned with Khaadi branding
- Reusable JavaScript product and cart logic
- Page Object Model-based test automation
- Documented installation and command reference (`COMMANDS.txt`)
- Traceability from requirements (FR/US) to test cases (TC/TS) to automated tests

The project provides a solid foundation for future backend integration, user authentication, and production deployment on static hosting platforms.

**[Insert Screenshot: Final project collage — homepage + cart + dashboard]**

---

## 12. FUTURE ENHANCEMENTS

| # | Enhancement | Description |
|---|-------------|-------------|
| 1 | **Backend API** | Node.js/PHP + MySQL for real products and orders |
| 2 | **User Authentication** | Login, registration, profile, order history |
| 3 | **Payment Integration** | JazzCash, Stripe, or PayPal checkout |
| 4 | **Admin Dashboard** | Product CRUD, order management, analytics |
| 5 | **Mobile Application** | React Native or Flutter app |
| 6 | **AI Integration** | Product recommendations, chatbot support |
| 7 | **Advanced Analytics** | Google Analytics, heatmaps, conversion tracking |
| 8 | **Cloud CI/CD** | GitHub Actions to run Selenium on every push |
| 9 | **Cross-browser Testing** | Selenium Grid for Firefox, Edge |
| 10 | **Accessibility (a11y)** | WCAG compliance, screen reader support |

**[Insert Screenshot: Future roadmap diagram]**

---

## APPENDIX

### Appendix A – Screenshots Checklist

Use this checklist when capturing screenshots for submission:

| # | Screenshot Description | Section | Captured (✓) |
|---|------------------------|---------|----------------|
| A1 | Title / cover page | Title Page | [ ] |
| A2 | Homepage (full page) | 1.1, 5.1 | [ ] |
| A3 | Fabric catalog with products | 1.6, 6.2 | [ ] |
| A4 | Product detail page | 2.6, 6.3 | [ ] |
| A5 | Shopping cart with items | 1.6, 6.3 | [ ] |
| A6 | Empty cart state | 6.3 | [ ] |
| A7 | Search results on Fabric page | 2.6, 6.2 | [ ] |
| A8 | Filters (price/color/size) | 6.2 | [ ] |
| A9 | About / Contact page | 5.1 | [ ] |
| A10 | Mobile or responsive view | 4.4 | [ ] |
| A11 | VS Code folder structure | 5.4 | [ ] |
| A12 | GitHub repository | 5.3 | [ ] |
| A13 | Use case diagram (open `documentation/diagrams/use-case-diagram.html`) | 2.5 | [ ] |
| A14 | System architecture diagram | 4.1 | [ ] |
| A15 | ER diagram (logical) | 4.2 | [ ] |
| A16 | Wireframe / mockup | 4.4 | [ ] |
| A17 | UML class/activity/sequence diagram | 4.5 | [ ] |
| A18 | JIRA/Trello board | 3.5 | [ ] |
| A19 | Terminal — pip install | 5.5 | [ ] |
| A20 | Terminal — pytest 32 passed | 6.4, 8.3 | [ ] |
| A21 | test-dashboard.html summary | 6.4, 8.3 | [ ] |
| A22 | test-dashboard.html test list | 6.4 | [ ] |
| A23 | Selenium Chrome (visible mode) | 8.3 | [ ] |
| A24 | Bug report table | 7.1 | [ ] |
| A25 | Netlify / deployment live URL | 9 | [ ] |
| A26 | Presentation slides (2–3 samples) | 10 | [ ] |
| A27 | Team photo / viva | 10 | [ ] |

---

### Appendix B – References

| Type | Reference |
|------|-----------|
| **Brand** | Khaadi official website — https://www.khaadi.com |
| **Selenium Docs** | https://www.selenium.dev/documentation/ |
| **pytest Docs** | https://docs.pytest.org/ |
| **MDN Web Docs** | HTML, CSS, JavaScript — https://developer.mozilla.org |
| **localStorage API** | https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage |
| **Web Design** | Responsive web design principles — W3C |
| **Testing** | Software Testing Fundamentals — ISTQB concepts |
| **Tools** | Python — https://www.python.org |
| **Tools** | webdriver-manager — https://github.com/SergeyPirogov/webdriver_manager |
| **Hosting** | Netlify Documentation — https://docs.netlify.com |

---

### Appendix C – Project Commands Quick Reference

*(Full list in project file `COMMANDS.txt`)*

```
cd "c:\Users\Admin\Downloads\Web Code\Web Code"
pip install -r requirements.txt
pytest
python run_tests.py
pytest -m smoke
start test-dashboard.html
```

---

**End of Documentation**

*Document Version: 1.0*  
*Project: Khaadi E-Commerce Web Application*  
*Last Updated: [Date]*
