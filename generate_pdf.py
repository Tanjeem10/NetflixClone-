import os
from fpdf import FPDF

class TechnicalDocPDF(FPDF):
    def header(self):
        # We don't display header on page 1 (Cover Page)
        if self.page_no() == 1:
            return
        
        # Header text
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(229, 9, 20)  # Netflix Red
        self.cell(0, 5, "NETFLIX CLONE", ln=0, align="L")
        
        self.set_font("Helvetica", "", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, "Technical Architecture & System Documentation", ln=1, align="R")
        
        # Draw a thin red line under header
        self.set_draw_color(229, 9, 20)
        self.set_line_width(0.4)
        self.line(15, self.get_y() + 2, 195, self.get_y() + 2)
        self.ln(6)

    def footer(self):
        # No footer on page 1 (Cover Page)
        if self.page_no() == 1:
            return
            
        self.set_y(-15)
        # Draw a thin gray line above footer
        self.set_draw_color(220, 220, 220)
        self.set_line_width(0.2)
        self.line(15, self.get_y() - 2, 195, self.get_y() - 2)
        
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(140, 140, 140)
        self.cell(0, 10, "Confidential - Netflix Clone Engineering", 0, 0, "L")
        self.cell(0, 10, f"Page {self.page_no()} of {{nb}}", 0, 0, "R")

    def chapter_title(self, num, title):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(20, 20, 20)
        # Visual Red indicator box
        self.set_fill_color(229, 9, 20)
        self.rect(15, self.get_y() + 1, 3, 6, "F")
        
        # Section text
        self.set_x(20)
        self.cell(0, 8, f"{num}. {title}", ln=1, align="L")
        self.ln(3)

    def heading_2(self, text):
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(60, 60, 60)
        self.cell(0, 6, text, ln=1, align="L")
        self.ln(2)

    def body_text(self, text, indent=0):
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(50, 50, 50)
        if indent > 0:
            self.set_x(15 + indent)
        self.multi_cell(0, 4.5, text)
        self.ln(3)

    def bullet_point(self, title, desc):
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(229, 9, 20) # Red bullet text
        self.set_x(20)
        self.cell(3, 4.5, chr(149), ln=0) # Bullet character
        
        self.set_text_color(30, 30, 30)
        self.cell(self.get_string_width(title) + 1, 4.5, f"{title}: ", ln=0)
        
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 4.5, desc)
        self.ln(1.5)

    def callout_box(self, text, title="NOTE"):
        current_y = self.get_y()
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(20, 20, 20)
        
        # Calculate lines
        self.set_font("Helvetica", "", 9)
        # We need to simulate lines to know height
        lines = len(self.multi_cell(172, 4, text, split_only=True))
        box_height = 8 + (lines * 4)
        
        # Draw background light gray box
        self.set_fill_color(245, 245, 245)
        self.rect(15, current_y, 180, box_height, "F")
        
        # Draw left border in red
        self.set_fill_color(229, 9, 20)
        self.rect(15, current_y, 1.5, box_height, "F")
        
        # Write title
        self.set_y(current_y + 2)
        self.set_x(18)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(229, 9, 20)
        self.cell(0, 4, title, ln=1)
        
        # Write body
        self.set_x(18)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(60, 60, 60)
        self.multi_cell(172, 4, text)
        self.set_y(current_y + box_height)
        self.ln(3)

def generate_pdf():
    pdf = TechnicalDocPDF(orientation="P", unit="mm", format="A4")
    pdf.alias_nb_pages()
    pdf.set_margins(15, 15, 15)
    pdf.add_page()
    
    # ----------------------------------------------------
    # PAGE 1: COVER PAGE
    # ----------------------------------------------------
    # Top background dark bar
    pdf.set_fill_color(20, 20, 20)
    pdf.rect(0, 0, 210, 110, "F")
    
    # Red stripe underneath
    pdf.set_fill_color(229, 9, 20)
    pdf.rect(0, 110, 210, 4, "F")
    
    # Title inside dark bar
    pdf.set_y(40)
    pdf.set_font("Helvetica", "B", 32)
    pdf.set_text_color(229, 9, 20) # Red
    pdf.cell(0, 12, "NETFLIX CLONE", ln=1, align="C")
    
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(255, 255, 255) # White
    pdf.cell(0, 10, "System Architecture & Implementation Guide", ln=1, align="C")
    
    pdf.set_font("Helvetica", "I", 11)
    pdf.set_text_color(180, 180, 180) # Light gray
    pdf.cell(0, 8, "A Full-Stack React & Node.js Application with PostgreSQL", ln=1, align="C")
    
    # Bottom metadata (on white background)
    pdf.set_y(150)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 8, "Technical Documentation", ln=1, align="C")
    
    # Table-like metadata metadata
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(80, 80, 80)
    
    # Draw centered metadata details
    labels = [
        ("Author", "AI Pair Programming Assistant"),
        ("Date Generated", "July 1, 2026"),
        ("Backend Tech Stack", "Node.js / Express.js / PostgreSQL (Aiven Cloud)"),
        ("Frontend Tech Stack", "Vite / React / TailwindCSS / Axios"),
        ("External APIs", "The Movie Database (TMDB) API"),
        ("Current Status", "Fully Functional & Running Locally")
    ]
    
    col_width_label = 45
    col_width_val = 110
    start_x = (210 - (col_width_label + col_width_val)) / 2
    
    for label, val in labels:
        pdf.set_x(start_x)
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(col_width_label, 6, f"{label}:", border=0, ln=0)
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(80, 80, 80)
        pdf.cell(col_width_val, 6, val, border=0, ln=1)

    # ----------------------------------------------------
    # PAGE 2: TABLE OF CONTENTS & OVERVIEW
    # ----------------------------------------------------
    pdf.add_page()
    pdf.chapter_title("1", "Executive Project Overview")
    
    pdf.body_text(
        "This project is a high-fidelity, full-stack clone of the Netflix web application. "
        "It provides a responsive, interactive streaming catalog interface integrated with "
        "secure user authentication (Registration/Login) and a persistence layer for saving "
        "personalized movie watchlists. The application is built using a modern decoupled architecture "
        "consisting of a React client powered by Vite and a backend REST API built on Express and Node.js. "
        "Data persistence for users and custom lists is managed via a PostgreSQL database."
    )
    
    pdf.heading_2("Core Architectural Goals")
    pdf.bullet_point("Responsive Cinematic UI", "Deliver a visually stunning interface that mimics the Netflix desktop experience, including responsive media layouts, scrollable rows, and custom hero banners.")
    pdf.bullet_point("Secure User Authentication", "Store user accounts securely with salted/hashed passwords and maintain stateless auth sessions using JWT (JSON Web Tokens).")
    pdf.bullet_point("Real-Time Catalog Integration", "Fetch, query, and stream movie details, categories, and trailer videos dynamically from The Movie Database (TMDB) REST APIs.")
    pdf.bullet_point("Watchlist Persistence", "Enable logged-in users to save movie titles to their private list, storing relationships in a relational PostgreSQL database.")
    
    pdf.ln(5)
    
    # Technology Stack Table
    pdf.heading_2("System Component Summary")
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(229, 9, 20)
    pdf.set_text_color(255, 255, 255)
    
    # Headers
    pdf.cell(40, 6, "Layer", border=1, align="C", fill=True)
    pdf.cell(55, 6, "Technologies Used", border=1, align="C", fill=True)
    pdf.cell(85, 6, "Key Responsibility / Role", border=1, align="C", fill=True)
    pdf.ln(6)
    
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(40, 40, 40)
    
    layers = [
        ("Frontend Client", "Vite, React 19, React Router, TailwindCSS", "User Interface, client-side routing, movie lists visualizer, authentication forms."),
        ("Backend Web Server", "Node.js, Express.js", "Exposes REST endpoints, validates auth headers, manages database queries, processes security hashing."),
        ("Database Layer", "PostgreSQL (Aiven Cloud hosted)", "Stores user profiles and favorites lists in relational schema. Handles queries with SSL encryption."),
        ("Third-Party API", "The Movie Database (TMDB) API", "Serves movies/TV metadata, posters, backdrops, genres, and YouTube trailer links.")
    ]
    
    for layer, tech, role in layers:
        current_y = pdf.get_y()
        # Draw cells (supporting multiline for role)
        pdf.cell(40, 10, layer, border=1)
        pdf.cell(55, 10, tech, border=1)
        # Use multicell for the description to auto wrap
        pdf.set_x(110)
        pdf.multi_cell(85, 5, role, border=1)
        pdf.set_y(current_y + 10)
        
    pdf.ln(5)

    # ----------------------------------------------------
    # PAGE 3: FRONTEND ARCHITECTURE
    # ----------------------------------------------------
    pdf.add_page()
    pdf.chapter_title("2", "Frontend Client Architecture")
    
    pdf.body_text(
        "The frontend client is structured as a single-page application (SPA) using React 19 and "
        "Vite. The design focuses on fluid animations, fast state rendering, and responsive grid layouts "
        "powered by TailwindCSS and Custom CSS. The client communicates with two external environments: "
        "The Movie Database (TMDB) API for cinematic content and the Express Node server for profile and watchlist changes."
    )
    
    pdf.heading_2("Key Frontend Directories & Modules")
    pdf.bullet_point("src/main.jsx & App.jsx", "The initialization entry points. App.jsx configures the Router, wrapping pages in route protection layers to block unauthenticated access to the main dashboard.")
    pdf.bullet_point("src/pages/", "Contains main page views: Home (promotional landing), Login/Register (auth screens), Browse (the main movie selector dashboard), and MyList (custom watchlist page).")
    pdf.bullet_point("src/components/", "Re-usable layout blocks including Navbar (floating black transparency header), Banner (hero section with autoplaying details), Row (horizontal slider loading movie lists), and MovieModal (overlay displaying details, ratings, and video players).")
    pdf.bullet_point("src/services/ & axios.js", "Defines base configurations. axios.js targets TMDB with custom API credentials, while backendAxios.js targets local port 5000 and auto-injects JWT tokens into request headers.")
    
    pdf.ln(4)
    pdf.callout_box(
        "To allow API requests to succeed, a local .env configuration file contains variables:\n"
        "- VITE_TMDB_API_KEY: The public API key used to fetch categories from TMDB.\n"
        "- VITE_API_URL: Set to http://localhost:5000/api to communicate with the Express server.",
        "FRONTEND CONFIGURATION (.env)"
    )
    
    pdf.heading_2("Visual Features & UX Polishing")
    pdf.bullet_point("Glassmorphism & Transparency", "The navigation header (Navbar) automatically transitions from a fully transparent background to a solid pitch black overlay when the user scrolls down, mimicking Netflix's actual UI.")
    pdf.bullet_point("Dynamic Hero Banner", "Upon loading the Browse dashboard, a random trending movie is selected, and its backdrop image, description, and play buttons are generated dynamically at the top of the viewport.")
    pdf.bullet_point("Responsive Sliders", "Movie rows respond to drag and scroll events. Hovering over a movie thumbnail scales the image and provides smooth visual feedback.")

    # ----------------------------------------------------
    # PAGE 4: BACKEND ARCHITECTURE
    # ----------------------------------------------------
    pdf.add_page()
    pdf.chapter_title("3", "Backend API & Database Architecture")
    
    pdf.body_text(
        "The backend is a Node.js runtime environment running an Express server. It functions "
        "as a secure proxy, providing endpoints for registration, login, and storing user watchlist "
        "preferences in a relational database. This decouples database credentials from the client, "
        "preventing malicious access to Postgres resources."
    )
    
    pdf.heading_2("Server Entry Point (server.js)")
    pdf.body_text(
        "The application starts at server.js, which loads environment variables from a local .env file, "
        "configures CORS and JSON parsers, mounts sub-routes, and runs database migration scripts. "
        "Upon starting, the server checks the PostgreSQL database connection and runs initial queries to "
        "ensure required schemas are fully constructed."
    )
    
    pdf.heading_2("PostgreSQL Database Schema")
    pdf.body_text(
        "The project connects to a remote PostgreSQL database hosted on Aiven Cloud. The schema consists of "
        "two primary tables with a one-to-many relationship linking users to their saved titles:"
    )
    
    # Table Schema representation in text
    pdf.set_font("Courier", "B", 9)
    pdf.set_text_color(229, 9, 20)
    pdf.cell(0, 5, "1. 'users' Table Schema (Authentication Profile)", ln=1)
    pdf.set_font("Courier", "", 8.5)
    pdf.set_text_color(60, 60, 60)
    pdf.multi_cell(0, 4.5, 
        "   - id: SERIAL PRIMARY KEY\n"
        "   - email: VARCHAR(255) UNIQUE NOT NULL\n"
        "   - password: VARCHAR(255) NOT NULL (bcrypt hashed hash)\n"
        "   - name: VARCHAR(255) DEFAULT 'User' (added via migration)\n"
        "   - phone: VARCHAR(255) DEFAULT '0000000000' (added via migration)\n"
        "   - created_at: TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
    )
    pdf.ln(2)
    
    pdf.set_font("Courier", "B", 9)
    pdf.set_text_color(229, 9, 20)
    pdf.cell(0, 5, "2. 'favorites' Table Schema (User Watchlist)", ln=1)
    pdf.set_font("Courier", "", 8.5)
    pdf.set_text_color(60, 60, 60)
    pdf.multi_cell(0, 4.5, 
        "   - id: SERIAL PRIMARY KEY\n"
        "   - user_id: INTEGER REFERENCES users(id) ON DELETE CASCADE\n"
        "   - movie_id: VARCHAR(50) NOT NULL (TMDB media resource ID)\n"
        "   - title: VARCHAR(255) NOT NULL\n"
        "   - poster_path: TEXT (relative path to TMDB cover asset)\n"
        "   - created_at: TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
        "   - UNIQUE(user_id, movie_id) (prevents duplicates per profile)"
    )
    pdf.ln(4)
    
    pdf.heading_2("Security & Encryption Layers")
    pdf.bullet_point("Password Hashing (bcrypt)", "Users' passwords are never stored in plain text. On registration, the server uses bcrypt to generate a secure salt and encrypt the password before persisting it to the database.")
    pdf.bullet_point("Stateless Authentication (JWT)", "Upon login, the server issues a JSON Web Token signed with a private key (JWT_SECRET). The client stores this token and includes it in the HTTP 'Authorization' header as a Bearer token for secure requests.")
    pdf.bullet_point("SSL Database Encryption", "Because the database is hosted in the cloud, connection configurations require SSL settings ('rejectUnauthorized: false') to encrypt all SQL queries in transit.")

    # ----------------------------------------------------
    # PAGE 5: SYSTEM WORKFLOWS (HOW IT WORKS)
    # ----------------------------------------------------
    pdf.add_page()
    pdf.chapter_title("4", "System Workflows & Data Flows")
    
    pdf.heading_2("Workflow A: User Authentication Flow")
    pdf.body_text(
        "1. Registration: The user inputs email, name, phone, and password in the Register form. "
        "The client sends a POST request to '/api/auth/register'. The server hashes the password with bcrypt, "
        "inserts the profile record into the PostgreSQL database, and responds with a success status.\n"
        "2. Login: The user enters credentials at '/login'. The client issues a POST request to '/api/auth/login'. "
        "The server fetches the user by email, compares password hashes via bcrypt, signs a JSON Web Token containing the "
        "user's ID, and returns the token and name to the client.\n"
        "3. Session Storage: The client saves the token in local storage (localStorage.setItem('token', ...)) and "
        "redirects the browser to '/browse'."
    )
    
    pdf.heading_2("Workflow B: Catalog Browsing & Movie Modal playback")
    pdf.body_text(
        "1. Categorized Listing: Upon entering '/browse', React triggers lifecycle hooks that invoke Axios requests "
        "targeting TMDB API. It concurrently loads 'Trending Now', 'Top Rated', 'Action Movies', 'Comedy Movies', etc.\n"
        "2. Media Modal: Clicking on any movie thumbnail opens the MovieModal. The modal fetches additional metadata "
        "from TMDB (such as video listings) to find trailers. If a YouTube trailer exists, it renders an iframe video player."
    )
    
    pdf.heading_2("Workflow C: Watchlist Favorites Sync Flow")
    pdf.body_text(
        "1. Adding Favorites: In the movie modal, the user clicks '+ My List'. The client issues a POST request to "
        "'/api/favorites' with the body { movie_id, title, poster_path }, passing the stored JWT in the headers. "
        "The server verifies the JWT, extracts user_id, and inserts a row into the 'favorites' table.\n"
        "2. Listing Favorites: Navigating to '/mylist' triggers a GET request to '/api/favorites'. The server selects "
        "all rows matching the user_id, and the frontend maps these rows to render custom movie grid cards.\n"
        "3. Removal: Clicking the checkmark/remove button in the modal sends a DELETE request to '/api/favorites/:movie_id'. "
        "The database deletes the row, and the client updates state to immediately remove the card from the UI."
    )
    
    pdf.ln(5)
    pdf.callout_box(
        "By separating TMDB catalogs from user preferences, the application achieves a highly scalable structure. "
        "The local database is only called for authorization and lightweight relational user data, "
        "while heavy image and video files are served directly from TMDB's globally distributed CDN.",
        "DESIGN EFFICIENCY NOTE"
    )
    
    # Save the PDF file
    output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "Netflix_Clone_Documentation.pdf"))
    pdf.output(output_path)
    print(f"PDF Successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_pdf()
