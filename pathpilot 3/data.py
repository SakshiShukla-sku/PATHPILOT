"""Static content: roles, skills, quiz questions, resources, project ideas,
badges, avatars, colours and motivational quotes.

Everything here works WITHOUT an AI key, so the app always has something
to show during a demo. When a Gemini key is set, the AI replaces most of
this with personalised content.
"""

# ---------------------------------------------------------------------------
# Career roles -> the 5 skills each role needs
# ---------------------------------------------------------------------------
ROLES = {
    # Tech
    "Data Scientist": ["Python", "Statistics", "SQL", "Machine Learning", "Data Visualization"],
    "ML Engineer": ["Python", "Machine Learning", "Deep Learning", "Linear Algebra", "Git"],
    "Web Developer": ["HTML & CSS", "JavaScript", "Git", "SQL", "APIs & Backend"],
    "Software Engineer": ["Python", "Data Structures", "Git", "SQL", "APIs & Backend"],
    "Cybersecurity Analyst": ["Networking", "Linux", "Security Fundamentals", "Python", "SQL"],
    "Cloud & DevOps Engineer": ["Linux", "Networking", "Cloud Basics", "Docker & CI/CD", "Git"],
    # Design
    "UI/UX Designer": ["Design Principles", "User Research", "Figma", "Prototyping", "HTML & CSS"],
    "Graphic Designer": ["Design Principles", "Typography & Colour", "Branding", "Adobe Tools", "Communication"],
    # Business
    "Product Manager": ["Product Thinking", "User Research", "Analytics", "Agile", "Communication"],
    "Digital Marketer": ["SEO", "Social Media Marketing", "Content Writing", "Analytics", "Communication"],
    "Business Analyst": ["Excel", "SQL", "Analytics", "Agile", "Communication"],
    "Financial Analyst": ["Accounting", "Excel", "Finance Basics", "Statistics", "Communication"],
    # Creative & Media
    "Content Creator": ["Video Editing", "Social Media Marketing", "Content Writing", "Branding", "Communication"],
    "Copywriter": ["Content Writing", "SEO", "Branding", "Social Media Marketing", "Communication"],
}

FIELDS = {"💻 Tech": "Tech", "🎨 Design": "Design", "📈 Business": "Business", "🎬 Creative & Media": "Creative"}

ROLE_INFO = {
    "Data Scientist": ("Tech", "📊", "Turn messy data into insights and predictions."),
    "ML Engineer": ("Tech", "🤖", "Build and ship machine-learning models."),
    "Web Developer": ("Tech", "🌐", "Create websites and web apps people love."),
    "Software Engineer": ("Tech", "💻", "Design, build and scale software systems."),
    "Cybersecurity Analyst": ("Tech", "🛡️", "Protect systems and data from attackers."),
    "Cloud & DevOps Engineer": ("Tech", "☁️", "Deploy, automate and run apps in the cloud."),
    "UI/UX Designer": ("Design", "🎨", "Design apps that are easy and delightful to use."),
    "Graphic Designer": ("Design", "🖌️", "Tell stories with visuals, logos and layouts."),
    "Product Manager": ("Business", "🧩", "Decide what to build and why, and lead the team."),
    "Digital Marketer": ("Business", "📣", "Grow brands with SEO, social and content."),
    "Business Analyst": ("Business", "📈", "Find problems in data and recommend fixes."),
    "Financial Analyst": ("Business", "💰", "Analyse money, markets and company performance."),
    "Content Creator": ("Creative", "🎬", "Build an audience with videos and posts."),
    "Copywriter": ("Creative", "✍️", "Write words that inform, persuade and sell."),
}

# ---------------------------------------------------------------------------
# Skills: 2 quiz questions, learning resources and starter project ideas each
# answer = index of the correct option
# ---------------------------------------------------------------------------
SKILLS = {
    "Python": {
        "questions": [
            {"q": "What does len([1, [2, 3], 4]) return?",
             "options": ["3", "4", "2", "Error"], "answer": 0},
            {"q": "Which of these creates a dictionary?",
             "options": ["[1, 2]", "(1, 2)", "{'a': 1}", "{1, 2}"], "answer": 2},
        ],
        "resources": [("Official Python Tutorial", "https://docs.python.org/3/tutorial/"),
                      ("Kaggle Learn: Python", "https://www.kaggle.com/learn/python")],
        "projects": ["Command-line expense tracker that saves to a CSV file",
                     "Quiz game that loads questions from a JSON file"],
    },
    "Statistics": {
        "questions": [
            {"q": "The median of [3, 1, 7, 5, 9] is:",
             "options": ["5", "7", "4", "25"], "answer": 0},
            {"q": "A p-value below 0.05 usually means:",
             "options": ["The null hypothesis is proven true",
                         "The result is statistically significant",
                         "The data has errors", "The sample is too small"], "answer": 1},
        ],
        "resources": [("Khan Academy: Statistics & Probability",
                       "https://www.khanacademy.org/math/statistics-probability")],
        "projects": ["Analyse your college attendance or marks data and report mean, median and spread",
                     "Simulate 10,000 dice rolls and compare the results to theory"],
    },
    "SQL": {
        "questions": [
            {"q": "Which clause filters rows AFTER grouping?",
             "options": ["WHERE", "HAVING", "ORDER BY", "LIMIT"], "answer": 1},
            {"q": "Which JOIN keeps all rows from the left table?",
             "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "SELF JOIN"], "answer": 1},
        ],
        "resources": [("Kaggle Learn: Intro to SQL", "https://www.kaggle.com/learn/intro-to-sql"),
                      ("SQLBolt interactive lessons", "https://sqlbolt.com/")],
        "projects": ["Library management database with books, members and loans tables",
                     "Answer 10 business questions on a sample sales database"],
    },
    "Machine Learning": {
        "questions": [
            {"q": "Predicting house prices is an example of:",
             "options": ["Classification", "Regression", "Clustering", "Reinforcement learning"], "answer": 1},
            {"q": "A model that does great on training data but badly on new data is:",
             "options": ["Underfitting", "Overfitting", "Normalised", "Regularised"], "answer": 1},
        ],
        "resources": [("Kaggle Learn: Intro to Machine Learning",
                       "https://www.kaggle.com/learn/intro-to-machine-learning"),
                      ("scikit-learn tutorials", "https://scikit-learn.org/stable/tutorial/index.html")],
        "projects": ["Spam vs not-spam SMS classifier with scikit-learn",
                     "Student performance predictor from study hours and attendance"],
    },
    "Data Visualization": {
        "questions": [
            {"q": "Best chart to show a trend over time?",
             "options": ["Pie chart", "Line chart", "Scatter plot", "Histogram"], "answer": 1},
            {"q": "A histogram shows:",
             "options": ["Parts of a whole", "Distribution of one numeric variable",
                         "Relationship of two categories", "Geographic data"], "answer": 1},
        ],
        "resources": [("Kaggle Learn: Data Visualization",
                       "https://www.kaggle.com/learn/data-visualization")],
        "projects": ["Dashboard of IPL or cricket stats with matplotlib/seaborn",
                     "Visualise your own screen-time or music listening data"],
    },
    "Deep Learning": {
        "questions": [
            {"q": "Which layer type is most common for image data?",
             "options": ["Convolutional", "Recurrent", "Embedding", "Dropout"], "answer": 0},
            {"q": "Backpropagation is used to:",
             "options": ["Load data", "Compute gradients to update weights",
                         "Split the dataset", "Choose the activation function"], "answer": 1},
        ],
        "resources": [("Kaggle Learn: Intro to Deep Learning",
                       "https://www.kaggle.com/learn/intro-to-deep-learning"),
                      ("fast.ai Practical Deep Learning", "https://course.fast.ai/")],
        "projects": ["Handwritten digit recogniser (MNIST) with a small CNN",
                     "Image classifier for 3 kinds of Indian street food"],
    },
    "Linear Algebra": {
        "questions": [
            {"q": "A 2x3 matrix multiplied by a 3x4 matrix gives a matrix of size:",
             "options": ["2x4", "3x3", "4x2", "Not possible"], "answer": 0},
            {"q": "The determinant of [[2, 0], [0, 3]] is:",
             "options": ["5", "6", "0", "1"], "answer": 1},
        ],
        "resources": [("3Blue1Brown: Essence of Linear Algebra",
                       "https://www.3blue1brown.com/topics/linear-algebra")],
        "projects": ["Matrix calculator (add, multiply, determinant, inverse) from scratch",
                     "Image compression using SVD with NumPy"],
    },
    "Git": {
        "questions": [
            {"q": "Which command creates a new branch and switches to it?",
             "options": ["git branch -d x", "git checkout -b x", "git merge x", "git push x"], "answer": 1},
            {"q": "git pull is roughly equal to:",
             "options": ["git fetch + git merge", "git add + git commit",
                         "git clone + git init", "git push + git fetch"], "answer": 0},
        ],
        "resources": [("Learn Git Branching (interactive)", "https://learngitbranching.js.org/")],
        "projects": ["Put all your college assignments on GitHub with a clean README",
                     "Contribute a small fix to an open-source repo"],
    },
    "HTML & CSS": {
        "questions": [
            {"q": "Which CSS property makes a flex container?",
             "options": ["display: flex", "position: flex", "float: flex", "flex: container"], "answer": 0},
            {"q": "Which tag is used for the largest heading?",
             "options": ["<head>", "<h6>", "<h1>", "<header>"], "answer": 2},
        ],
        "resources": [("MDN: Learn web development", "https://developer.mozilla.org/en-US/docs/Learn")],
        "projects": ["Personal portfolio website", "Clone the landing page of your favourite app"],
    },
    "JavaScript": {
        "questions": [
            {"q": "What does `typeof []` return?",
             "options": ["'array'", "'object'", "'list'", "'undefined'"], "answer": 1},
            {"q": "Which keyword declares a variable that cannot be reassigned?",
             "options": ["var", "let", "const", "static"], "answer": 2},
        ],
        "resources": [("javascript.info", "https://javascript.info/"),
                      ("freeCodeCamp JavaScript", "https://www.freecodecamp.org/learn")],
        "projects": ["To-do app with local storage", "Weather app using a free weather API"],
    },
    "APIs & Backend": {
        "questions": [
            {"q": "Which HTTP method is usually used to CREATE a resource?",
             "options": ["GET", "POST", "DELETE", "HEAD"], "answer": 1},
            {"q": "HTTP status code 404 means:",
             "options": ["Server error", "Not found", "Unauthorised", "Success"], "answer": 1},
        ],
        "resources": [("FastAPI tutorial", "https://fastapi.tiangolo.com/tutorial/")],
        "projects": ["REST API for a notes app with FastAPI + SQLite",
                     "URL shortener backend"],
    },
    "Data Structures": {
        "questions": [
            {"q": "Which structure follows Last-In-First-Out?",
             "options": ["Queue", "Stack", "Heap", "Graph"], "answer": 1},
            {"q": "Average lookup time in a hash table is:",
             "options": ["O(1)", "O(n)", "O(log n)", "O(n^2)"], "answer": 0},
        ],
        "resources": [("NeetCode roadmap", "https://neetcode.io/roadmap")],
        "projects": ["Implement a stack, queue and linked list from scratch with tests",
                     "Visualiser for sorting algorithms"],
    },
    # ------------------------------------------------------------ Tech ---
    "Networking": {
        "questions": [
            {"q": "Which protocol turns domain names into IP addresses?",
             "options": ["HTTP", "DNS", "FTP", "SMTP"], "answer": 1},
            {"q": "Port 443 is normally used by:", "options": ["HTTPS", "SSH", "FTP", "DNS"], "answer": 0},
        ],
        "resources": [("Cisco Networking Academy", "https://www.netacad.com/")],
        "projects": ["Map your home network and explain what each device does",
                     "Simple Python tool that checks which common ports are open on your own laptop"],
    },
    "Linux": {
        "questions": [
            {"q": "Which command lists the files in a folder?", "options": ["cd", "ls", "rm", "pwd"], "answer": 1},
            {"q": "chmod is used to:", "options": ["Change file permissions", "Change directory",
                                                   "Show memory usage", "Create a user"], "answer": 0},
        ],
        "resources": [("Linux Journey", "https://linuxjourney.com/"),
                      ("OverTheWire: Bandit", "https://overthewire.org/wargames/bandit/")],
        "projects": ["Finish OverTheWire Bandit levels 0-10 and write notes on each",
                     "Bash script that backs up a folder every day"],
    },
    "Security Fundamentals": {
        "questions": [
            {"q": "Phishing is:", "options": ["A type of firewall", "Tricking people into revealing information",
                                              "An encryption method", "A backup technique"], "answer": 1},
            {"q": "The CIA triad stands for:",
             "options": ["Confidentiality, Integrity, Availability", "Code, Internet, Access",
                         "Cyber, Intelligence, Analysis", "Control, Identity, Audit"], "answer": 0},
        ],
        "resources": [("TryHackMe", "https://tryhackme.com/"),
                      ("OWASP Top 10", "https://owasp.org/www-project-top-ten/")],
        "projects": ["Password strength checker app with tips",
                     "Security checklist, then audit your own accounts and devices"],
    },
    "Cloud Basics": {
        "questions": [
            {"q": "IaaS, PaaS and SaaS describe:", "options": ["Programming languages", "Cloud service models",
                                                               "Database types", "Network cables"], "answer": 1},
            {"q": "Which AWS service stores files (objects)?", "options": ["S3", "Lambda", "EC2", "IAM"], "answer": 0},
        ],
        "resources": [("AWS Skill Builder", "https://skillbuilder.aws/"),
                      ("Google Cloud Skills Boost", "https://www.cloudskillsboost.google/")],
        "projects": ["Host your portfolio site on a cloud free tier", "Deploy a small Python API to the cloud"],
    },
    "Docker & CI/CD": {
        "questions": [
            {"q": "A Docker image is:", "options": ["A running container", "A template used to create containers",
                                                    "A virtual machine", "A log file"], "answer": 1},
            {"q": "CI/CD mainly automates:", "options": ["Building, testing and deploying code",
                                                         "Writing documentation", "Designing logos", "Hiring"],
             "answer": 0},
        ],
        "resources": [("Docker: Get started", "https://docs.docker.com/get-started/"),
                      ("GitHub Actions docs", "https://docs.github.com/en/actions")],
        "projects": ["Dockerise a Python app", "GitHub Actions workflow that runs tests on every push"],
    },
    # ---------------------------------------------------------- Design ---
    "Design Principles": {
        "questions": [
            {"q": "Which principle groups related items close together?",
             "options": ["Proximity", "Contrast", "Repetition", "Alignment"], "answer": 0},
            {"q": "White space in a design is used to:",
             "options": ["Waste screen area", "Improve readability and focus", "Fill gaps with colour",
                         "Hide content"], "answer": 1},
        ],
        "resources": [("Canva Design School", "https://www.canva.com/designschool/"),
                      ("Material Design 3", "https://m3.material.io/")],
        "projects": ["Redesign a college notice-board poster", "Style guide for a fictional café"],
    },
    "User Research": {
        "questions": [
            {"q": "A user persona is:", "options": ["A real customer's login",
                                                    "A fictional profile representing a group of users",
                                                    "A type of survey", "A design tool"], "answer": 1},
            {"q": "Which method best reveals WHY users struggle?",
             "options": ["A/B test", "User interviews", "Server logs", "Pricing page"], "answer": 1},
        ],
        "resources": [("Nielsen Norman Group articles", "https://www.nngroup.com/articles/")],
        "projects": ["Interview 5 classmates about how they find study material, then write a summary",
                     "3 personas for a campus food-ordering app"],
    },
    "Figma": {
        "questions": [
            {"q": "Auto Layout in Figma is mainly used to:",
             "options": ["Export images", "Make frames resize and space content automatically",
                         "Add comments", "Change fonts"], "answer": 1},
            {"q": "A reusable design element in Figma is called a:",
             "options": ["Layer", "Component", "Plugin", "Frame"], "answer": 1},
        ],
        "resources": [("Figma Help Center & tutorials", "https://help.figma.com/")],
        "projects": ["Design 3 screens of a habit-tracker app", "Recreate a popular app's login screen pixel-perfect"],
    },
    "Prototyping": {
        "questions": [
            {"q": "A low-fidelity prototype is usually:", "options": ["A finished app", "A rough sketch or wireframe",
                                                                      "A marketing video", "Production code"],
             "answer": 1},
            {"q": "Why test a prototype with users before coding?",
             "options": ["It's required by law", "To find usability problems cheaply", "To pick fonts",
                         "To speed up servers"], "answer": 1},
        ],
        "resources": [("Google UX Design Certificate",
                       "https://www.coursera.org/professional-certificates/google-ux-design")],
        "projects": ["Clickable prototype of a library seat-booking app",
                     "Wireframe to high-fidelity flow for an event registration app"],
    },
    "Typography & Colour": {
        "questions": [
            {"q": "Serif fonts have:", "options": ["Small strokes at the ends of letters", "No strokes at all",
                                                   "Only capital letters", "A handwritten style"], "answer": 0},
            {"q": "Complementary colours are:", "options": ["Next to each other on the colour wheel",
                                                            "Opposite each other on the colour wheel",
                                                            "Shades of grey", "Always red and pink"], "answer": 1},
        ],
        "resources": [("Google Fonts Knowledge", "https://fonts.google.com/knowledge"),
                      ("Canva Design School", "https://www.canva.com/designschool/")],
        "projects": ["3 colour palettes + font pairings for different moods",
                     "Typographic poster of your favourite quote"],
    },
    "Branding": {
        "questions": [
            {"q": "A brand identity includes:", "options": ["Only the logo", "Logo, colours, typography and voice",
                                                            "Only the company name", "The office address"],
             "answer": 1},
            {"q": "A brand's 'tone of voice' is:", "options": ["Its jingle", "How it communicates in words",
                                                              "Its price", "Its website speed"], "answer": 1},
        ],
        "resources": [("HubSpot Academy", "https://academy.hubspot.com/")],
        "projects": ["Full brand kit for a student-run startup", "Rebrand a local shop: logo, colours, social posts"],
    },
    "Adobe Tools": {
        "questions": [
            {"q": "Which Adobe app is best for vector logos?",
             "options": ["Photoshop", "Illustrator", "Premiere Pro", "Lightroom"], "answer": 1},
            {"q": "Layers in Photoshop let you:", "options": ["Edit parts of an image separately", "Print faster",
                                                             "Record audio", "Write code"], "answer": 0},
        ],
        "resources": [("Adobe Learn", "https://www.adobe.com/learn")],
        "projects": ["Movie-style poster for your college fest", "Vector logo plus a matching icon set"],
    },
    # -------------------------------------------------------- Business ---
    "Communication": {
        "questions": [
            {"q": "The best way to open a presentation is:",
             "options": ["Reading slides word for word", "A clear hook and your main point",
                         "Your list of references", "Apologising for being nervous"], "answer": 1},
            {"q": "Active listening means:", "options": ["Waiting for your turn to talk",
                                                        "Focusing fully, then summarising what you heard",
                                                        "Only taking notes", "Interrupting with ideas"],
             "answer": 1},
        ],
        "resources": [("Toastmasters resources", "https://www.toastmasters.org/resources")],
        "projects": ["Record a 3-minute pitch for your dream startup",
                     "Write and present a case study of a product you love"],
    },
    "Product Thinking": {
        "questions": [
            {"q": "An MVP is:", "options": ["Most Valuable Player",
                                           "The smallest product that tests your key idea with users",
                                           "The final version", "A marketing plan"], "answer": 1},
            {"q": "Which framework scores features by Reach, Impact, Confidence and Effort?",
             "options": ["SWOT", "RICE", "MoSCoW", "AIDA"], "answer": 1},
        ],
        "resources": [("Atlassian: Product management guide", "https://www.atlassian.com/agile/product-management")],
        "projects": ["Write a product spec (PRD) for a new feature in an app you use daily",
                     "Teardown: why a food-delivery app designed its onboarding the way it did"],
    },
    "Agile": {
        "questions": [
            {"q": "In Scrum, a sprint is:", "options": ["A daily meeting", "A fixed time-box to deliver work",
                                                       "A bug report", "A coding language"], "answer": 1},
            {"q": "A user story is usually written as:",
             "options": ["As a <user>, I want <goal> so that <reason>", "Function name + parameters",
                         "A list of bugs", "A test case"], "answer": 0},
        ],
        "resources": [("Atlassian Agile Coach", "https://www.atlassian.com/agile")],
        "projects": ["Run your next group assignment as two 1-week sprints on a Trello board",
                     "Backlog of 15 user stories for a campus app"],
    },
    "SEO": {
        "questions": [
            {"q": "SEO stands for:", "options": ["Search Engine Optimisation", "Social Engagement Online",
                                                 "Site Error Output", "Sales Email Outreach"], "answer": 0},
            {"q": "Which helps a page rank higher?", "options": ["Keyword stuffing",
                                                                 "Relevant content and quality backlinks",
                                                                 "Hidden text", "Very slow loading"], "answer": 1},
        ],
        "resources": [("Google SEO Starter Guide",
                       "https://developers.google.com/search/docs/fundamentals/seo-starter-guide")],
        "projects": ["Start a blog and rank one post for a niche keyword", "SEO audit of your college website"],
    },
    "Social Media Marketing": {
        "questions": [
            {"q": "Engagement rate measures:", "options": ["Followers only",
                                                          "Interactions relative to reach or followers",
                                                          "Ad spend", "Number of posts"], "answer": 1},
            {"q": "The best way to grow an audience organically is:",
             "options": ["Buying followers", "Consistent, valuable content for a niche",
                         "Posting the same thing everywhere", "Only running giveaways"], "answer": 1},
        ],
        "resources": [("Meta Blueprint", "https://www.facebook.com/business/learn"),
                      ("HubSpot Academy", "https://academy.hubspot.com/")],
        "projects": ["30-day Instagram content plan for a local café",
                     "Grow a themed page (e.g. anime facts) to 500 followers"],
    },
    "Content Writing": {
        "questions": [
            {"q": "A strong headline is:", "options": ["Long and vague", "Clear, specific and benefit-driven",
                                                      "All capital letters", "Full of jargon"], "answer": 1},
            {"q": "In marketing copy, CTA means:", "options": ["Call To Action", "Content Type Analysis",
                                                              "Copy Text Area", "Customer Tracking App"],
             "answer": 0},
        ],
        "resources": [("HubSpot Academy: Content marketing", "https://academy.hubspot.com/")],
        "projects": ["5 blog posts on a niche you love", "Rewrite a product page to make it clearer"],
    },
    "Analytics": {
        "questions": [
            {"q": "Conversion rate =", "options": ["Visitors ÷ conversions", "Conversions ÷ visitors × 100",
                                                  "Clicks × impressions", "Revenue − cost"], "answer": 1},
            {"q": "A KPI is a:", "options": ["Key performance indicator", "Kind of pie chart",
                                             "Keyboard shortcut", "Coding language"], "answer": 0},
        ],
        "resources": [("Google Skillshop (Analytics)", "https://skillshop.withgoogle.com/")],
        "projects": ["Analyse a public e-commerce dataset and present 5 insights",
                     "KPI dashboard in Google Sheets"],
    },
    "Excel": {
        "questions": [
            {"q": "Which function looks up a value in a table?",
             "options": ["SUM", "VLOOKUP / XLOOKUP", "LEN", "TODAY"], "answer": 1},
            {"q": "A Pivot Table is used to:", "options": ["Draw shapes", "Summarise and group large data",
                                                          "Spell check", "Protect a sheet"], "answer": 1},
        ],
        "resources": [("Microsoft Excel help & learning", "https://support.microsoft.com/en-us/excel")],
        "projects": ["Budget tracker with charts and conditional formatting", "Sales dashboard with pivot tables"],
    },
    "Accounting": {
        "questions": [
            {"q": "Assets =", "options": ["Liabilities + Equity", "Revenue − Expenses",
                                          "Equity − Liabilities", "Cash + Profit"], "answer": 0},
            {"q": "Which statement shows profit over a period?",
             "options": ["Balance sheet", "Income statement (P&L)", "Cash register", "Trial balance"], "answer": 1},
        ],
        "resources": [("Khan Academy: Finance & capital markets",
                       "https://www.khanacademy.org/economics-finance-domain/core-finance")],
        "projects": ["Summarise a listed company's 3 financial statements from its annual report",
                     "Track a month of expenses in a ledger"],
    },
    "Finance Basics": {
        "questions": [
            {"q": "Inflation is 6% and your savings earn 4%. Your real return is roughly:",
             "options": ["+10%", "-2%", "+2%", "0%"], "answer": 1},
            {"q": "Diversification means:", "options": ["Putting all your money in one stock",
                                                       "Spreading investments to reduce risk",
                                                       "Only saving cash", "Borrowing to invest"], "answer": 1},
        ],
        "resources": [("Zerodha Varsity", "https://zerodha.com/varsity/")],
        "projects": ["Compare 3 companies in one sector using key ratios", "SIP vs lump-sum calculator in Python"],
    },
    # -------------------------------------------------------- Creative ---
    "Video Editing": {
        "questions": [
            {"q": "A 'J-cut' is when:", "options": ["The next clip's audio starts before its video",
                                                   "The video freezes", "Colour is graded", "The clip is reversed"],
             "answer": 0},
            {"q": "A common frame rate for YouTube videos is:",
             "options": ["5 fps", "24–30 fps", "500 fps", "1 fps"], "answer": 1},
        ],
        "resources": [("DaVinci Resolve free training",
                       "https://www.blackmagicdesign.com/products/davinciresolve/training")],
        "projects": ["60-second reel about your college", "2-minute vlog with B-roll, music and captions"],
    },
}

# ---------------------------------------------------------------------------
# Badges
# ---------------------------------------------------------------------------
STREAK_MILESTONES = [10, 20, 50, 100, 200, 300, 400, 500]

BADGES = {
    "welcome": {"icon": "👋", "name": "Welcome Aboard", "desc": "Created your account"},
    "first_quiz": {"icon": "🧠", "name": "Self-Aware", "desc": "Completed your first skill assessment"},
    "first_roadmap": {"icon": "🗺️", "name": "Pathfinder", "desc": "Generated your first roadmap"},
    "first_task": {"icon": "✅", "name": "First Step", "desc": "Completed your first roadmap task"},
    "roadmap_25": {"icon": "🚀", "name": "Lift Off", "desc": "Finished 25% of your roadmap"},
    "roadmap_100": {"icon": "🏆", "name": "Finisher", "desc": "Finished 100% of your roadmap"},
    "first_project": {"icon": "🛠️", "name": "Builder", "desc": "Got your first project checked by the AI tutor"},
    "five_projects": {"icon": "🏗️", "name": "Architect", "desc": "Got 5 projects checked"},
}
_STREAK_ICONS = ["🔥", "🔥", "⚡", "💎", "🌟", "👑", "🐉", "🌌"]
for _days, _icon in zip(STREAK_MILESTONES, _STREAK_ICONS):
    BADGES[f"streak_{_days}"] = {"icon": _icon, "name": f"{_days}-Day Streak",
                                 "desc": f"Learned {_days} days in a row"}

# ---------------------------------------------------------------------------
# Profile customisation
# ---------------------------------------------------------------------------
FUN_AVATARS = ["🦊", "🐼", "🐯", "🦉", "🐉", "🤖", "👩‍💻", "👨‍💻", "🧙", "🥷", "🦸", "🚀", "🎧", "🌸", "⚡", "🐺"]

THEME_COLORS = {
    "Ocean Blue": "#2563EB",
    "Sakura Pink": "#DB2777",
    "Forest Green": "#16A34A",
    "Royal Purple": "#7C3AED",
    "Sunset Orange": "#EA580C",
    "Teal": "#0D9488",
    "Crimson": "#DC2626",
}

# ---------------------------------------------------------------------------
# Motivational quotes (used when the AI is offline, and mixed in otherwise)
# ---------------------------------------------------------------------------
QUOTES = [
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Small daily improvements over time lead to stunning results.", "Robin Sharma"),
    ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson"),
    ("The expert in anything was once a beginner.", "Helen Hayes"),
    ("You don't have to be great to start, but you have to start to be great.", "Zig Ziglar"),
    ("Success is the sum of small efforts, repeated day in and day out.", "Robert Collier"),
    ("An investment in knowledge pays the best interest.", "Benjamin Franklin"),
    ("Dream is not that which you see while sleeping, it is something that does not let you sleep.",
     "A. P. J. Abdul Kalam"),
    ("Arise, awake, and stop not till the goal is reached.", "Swami Vivekananda"),
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Learning never exhausts the mind.", "Leonardo da Vinci"),
]


# ---------------------------------------------------------------------------
# Avatars: anime characters are drawn in graphics.py; emoji icons are listed here
# ---------------------------------------------------------------------------
from graphics import ANIME_FEMALE, ANIME_MALE  # noqa: E402

AVATARS = ANIME_FEMALE + ANIME_MALE + FUN_AVATARS

# ---------------------------------------------------------------------------
# "Not sure?" career survey: every answer adds points to some traits, every
# role has a trait profile, and roles are ranked by how close the match is.
# ---------------------------------------------------------------------------
TRAITS = {
    "analytical": "Analytical thinking", "creative": "Creativity", "technical": "Hands-on tech",
    "people": "People skills", "business": "Business sense", "visual": "Visual eye",
    "writing": "Words & writing", "systems": "Systems & security",
}

ROLE_TRAITS = {
    "Data Scientist": {"analytical": 3, "technical": 2, "business": 1},
    "ML Engineer": {"analytical": 2, "technical": 3, "systems": 1},
    "Web Developer": {"technical": 3, "creative": 1, "visual": 1},
    "Software Engineer": {"technical": 3, "systems": 2, "analytical": 1},
    "Cybersecurity Analyst": {"systems": 3, "technical": 2, "analytical": 1},
    "Cloud & DevOps Engineer": {"systems": 3, "technical": 2},
    "UI/UX Designer": {"creative": 2, "visual": 3, "people": 1},
    "Graphic Designer": {"creative": 3, "visual": 3},
    "Product Manager": {"business": 3, "people": 2, "analytical": 1, "creative": 1},
    "Digital Marketer": {"business": 2, "creative": 1, "writing": 1, "people": 1, "analytical": 1},
    "Business Analyst": {"analytical": 3, "business": 2, "people": 1},
    "Financial Analyst": {"analytical": 3, "business": 3},
    "Content Creator": {"creative": 3, "visual": 1, "people": 2, "writing": 1},
    "Copywriter": {"writing": 3, "creative": 2, "business": 1},
}

CAREER_SURVEY = [
    {"q": "It's a free Saturday. What sounds most fun?",
     "options": {"Building or tinkering with a gadget or app": {"technical": 2, "systems": 1},
                 "Drawing, editing photos or videos": {"creative": 2, "visual": 2},
                 "Solving puzzles and brain teasers": {"analytical": 2, "systems": 1},
                 "Hanging out and organising something with friends": {"people": 2, "business": 1}}},
    {"q": "Your group project is starting. Which role do you grab?",
     "options": {"The one who researches the numbers and facts": {"analytical": 2},
                 "The one who designs the slides and visuals": {"visual": 2, "creative": 1},
                 "The one who leads, plans and keeps everyone on track": {"business": 2, "people": 1},
                 "The one who writes the report and the script": {"writing": 2, "creative": 1}}},
    {"q": "Which school subject do you enjoy most?",
     "options": {"Maths, statistics or physics": {"analytical": 2, "technical": 1},
                 "Computer science": {"technical": 2, "systems": 1},
                 "Art, design or media": {"creative": 2, "visual": 2},
                 "Languages, economics or business studies": {"writing": 1, "business": 2}}},
    {"q": "When a gadget stops working, you...",
     "options": {"Dig into settings and logs until it's fixed": {"technical": 2, "systems": 2},
                 "Look for patterns in when it breaks": {"analytical": 2},
                 "Think about how the product could be easier to use": {"visual": 1, "creative": 1, "people": 1},
                 "Ask someone, then share the fix with others": {"people": 2}}},
    {"q": "Which of these would make you proudest?",
     "options": {"An app or website that thousands of people use": {"technical": 2, "creative": 1},
                 "A report whose insights changed a big decision": {"analytical": 2, "business": 1},
                 "A video, brand or design people love": {"creative": 2, "visual": 2},
                 "A product or campaign I led from idea to launch": {"business": 2, "people": 1}}},
    {"q": "How do you feel about working with data and spreadsheets?",
     "options": {"Love it, patterns are exciting": {"analytical": 3},
                 "Fine if it helps me make decisions": {"business": 1, "analytical": 1},
                 "I'd rather build the thing than analyse it": {"technical": 2},
                 "I prefer working with words or visuals": {"writing": 1, "visual": 1, "creative": 1}}},
    {"q": "Which sounds like your kind of challenge?",
     "options": {"Protecting a system from hackers": {"systems": 3},
                 "Making a complicated idea simple and beautiful": {"visual": 2, "creative": 1, "writing": 1},
                 "Teaching a computer to learn from examples": {"analytical": 1, "technical": 2},
                 "Convincing people to try something new": {"people": 2, "business": 1, "writing": 1}}},
    {"q": "How do you like to work?",
     "options": {"Deep focus, mostly alone, on a hard problem": {"technical": 1, "analytical": 1, "systems": 1},
                 "Constantly talking to people and users": {"people": 3},
                 "Mix of creative bursts and quiet polishing": {"creative": 2, "visual": 1},
                 "Juggling priorities and making calls": {"business": 2, "people": 1}}},
    {"q": "Pick the tool you'd most like to master.",
     "options": {"A programming language": {"technical": 3},
                 "A design tool like Figma or Photoshop": {"visual": 2, "creative": 1},
                 "Excel, SQL or a BI dashboard": {"analytical": 2, "business": 1},
                 "A camera, an editing suite or a keyboard full of words": {"creative": 1, "writing": 1, "people": 1}}},
    {"q": "Which headline would you most like to read about yourself?",
     "options": {"'Teen builds app that goes viral'": {"technical": 2, "creative": 1},
                 "'Young analyst predicts market shift'": {"analytical": 2, "business": 2},
                 "'Creator's channel hits one million fans'": {"creative": 2, "people": 2},
                 "'Designer's work wins global award'": {"visual": 2, "creative": 2}}},
]

# ---------------------------------------------------------------------------
# Skill preferences (first-login profile setup)
# ---------------------------------------------------------------------------
EXPERIENCE_LEVELS = ["Complete beginner", "Know the basics", "Intermediate", "Advanced"]
GOALS = ["💼 Get a job", "🎓 Land an internship", "🔄 Switch careers", "🌱 Just exploring", "🤔 Not sure yet, help me find out"]
NOT_SURE_GOAL = GOALS[-1]
