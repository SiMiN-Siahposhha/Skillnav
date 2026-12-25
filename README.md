# SkillNav
### Smart Learning Roadmap & Skill Development Platform

<p align="center">
  <strong>Discover Your Potential. Choose Your Path. Build Your Future.</strong>
</p>

---

## Overview

**SkillNav** is a web-based learning guidance platform designed to help users discover their interests, explore technology-related career paths, assess their skills, and follow structured learning roadmaps.

The platform provides a personalized learning experience for two age groups: teenagers and adults. Based on the user's age, SkillNav displays an appropriate learning environment and roadmap.

SkillNav aims to make the process of choosing and developing technical skills more structured, accessible, and goal-oriented.

## Key Features

- **Age-Based User Experience:** Automatically assigns users to the Teen or Adult panel based on their age.
- **Interactive Learning Roadmaps:** Visual roadmaps that represent learning paths and skill progression.
- **Interest Assessment:** Helps users identify their interests in different technology fields.
- **Skill Assessments:** Provides skill-based quizzes and displays assessment results.
- **Personal Dashboard:** Displays user information, assessment history, and learning progress.
- **English Learning:** Includes general and technology-related English learning assessments.
- **Algorithm & Flowchart Practice:** Provides an interactive environment for practicing algorithmic thinking.
- **Personal Learning Desk:** Allows users to select skills and track completed learning activities.
- **Progress Insights:** Presents assessment performance, topic-based results, and suggested next steps.
- **Light & Dark Themes:** Supports both visual themes.
- **Persian Calendar:** Supports Persian date selection for user birth dates.
- **Responsive Interface:** Designed to work across different screen sizes.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | Web framework and API development |
| SQLite | Local data storage |
| HTML5 | Page structure |
| CSS3 | Interface styling |
| JavaScript | Interactive functionality |
| Jinja2 | HTML templating |
| Uvicorn | ASGI server |

## Project Structure

```text
SkillNav-MVP/
│
├── app/
│   ├── main.py
│   ├── db.py
│   ├── questions.py
│   ├── english.py
│   ├── desk.py
│   │
│   ├── static/
│   │   ├── style.css
│   │   ├── app.js
│   │   ├── roadmap.js
│   │   ├── ui.js
│   │   ├── desk.js
│   │   ├── insights.js
│   │   ├── game.js
│   │   └── english.js
│   │
│   └── templates/
│       └── index.html
│
├── requirements.txt
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3.10 or higher
- Git (optional)
- A web browser

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/SkillNav.git
```

### 2. Navigate to the Project Directory

```bash
cd SkillNav
```

### 3. Create a Virtual Environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m uvicorn app.main:app --reload
```

### 6. Open the Application

Visit the following address in your browser:

```text
http://127.0.0.1:8000
```

## Age-Based Learning System

SkillNav categorizes users according to their age:

| Age | User Panel |
|---|---|
| 15 years and younger | Teen Panel |
| Above 15 years | Adult Panel |

Each panel provides a learning experience designed for its target age group.

## Learning & Assessment Process

The main user journey follows these steps:

1. Register and enter personal information.
2. Access the age-appropriate dashboard.
3. Explore the available learning roadmap.
4. Complete the interest assessment.
5. Choose a learning skill.
6. Take the relevant skill assessment.
7. Review assessment results and strengths.
8. Follow learning activities and track progress.

## Current Project Status

**Version:** 1.0.0  
**Release:** MVP (Minimum Viable Product)  
**Status:** Initial Development

SkillNav is currently an MVP. Its core learning guidance, assessment, roadmap, and progress-tracking features are implemented in an initial form.

Some advanced capabilities are planned for future releases.

## Future Development

Planned improvements include:

- AI-powered personalized learning recommendations.
- Advanced skill and performance analysis.
- Secure user authentication and authorization.
- Persistent cloud-based database infrastructure.
- Expanded learning roadmaps and assessment content.
- More advanced progress analytics.
- Additional career guidance features.

## Important Notes

- The current version uses a local SQLite database.
- User registration is a demonstration feature and does not provide production-grade authentication.
- Assessment results and learning recommendations are based on predefined application logic.
- The current MVP does not include a fully implemented AI recommendation engine.
- Persistent cloud storage and production security require additional configuration before public production use.

## Project Vision

SkillNav aims to become an intelligent learning guidance platform that connects users' interests, abilities, and educational goals with structured learning paths.

By combining personalized roadmaps, skill assessments, progress tracking, and future AI-powered recommendations, SkillNav seeks to make technology education more accessible and purposeful.

---

<p align="center">
  <strong>SkillNav — Find Your Path. Shape Your Future.</strong>
</p>

