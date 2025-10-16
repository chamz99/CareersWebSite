# Career Guidance Website

## Overview
A Flask-based career guidance website that helps users explore different career paths and find the perfect fit for their skills and interests. The site provides detailed information about various careers across multiple categories including Technology, Healthcare, Business, and Creative Arts.

## Project Information
- **Purpose**: Provide career guidance and information to help users make informed career decisions
- **Framework**: Flask (Python web framework)
- **Current State**: Fully functional with multiple career categories and detailed career information

## Recent Changes
- **October 16, 2025**: Initial project setup
  - Created Flask application with career guidance functionality
  - Implemented 4 career categories with 3 careers each
  - Built responsive UI with HTML templates and CSS styling
  - Configured workflow for development server on port 5000
  - Set up deployment configuration with Gunicorn for production

## Project Architecture

### File Structure
```
.
├── app.py                 # Main Flask application
├── templates/             # HTML templates
│   ├── base.html         # Base template with common layout
│   ├── index.html        # Homepage with career categories
│   ├── category.html     # Category page listing careers
│   └── career_detail.html # Individual career details page
├── static/
│   └── css/
│       └── style.css     # Stylesheet for the website
├── .replit               # Replit configuration
├── .gitignore            # Git ignore file (Python)
└── README.md             # Project description
```

### Technology Stack
- **Backend**: Python 3.11 with Flask 3.1.2
- **Frontend**: HTML5, CSS3 (no JavaScript frameworks)
- **Production Server**: Gunicorn 23.0.0
- **Development Server**: Flask built-in (runs on 0.0.0.0:5000)

### Features
1. **Career Categories**: Technology, Healthcare, Business, Creative Arts
2. **Career Information**: Each career includes:
   - Description
   - Salary range
   - Education requirements
   - Key skills needed
   - Getting started tips
3. **Responsive Design**: Mobile-friendly layout
4. **Easy Navigation**: Breadcrumb navigation and back links

### Routes
- `/` - Homepage with all career categories
- `/category/<category_id>` - List of careers in a specific category
- `/career/<category_id>/<career_index>` - Detailed view of a specific career

## Development

### Running Locally
The project uses a workflow called "Server" that runs:
```bash
python app.py
```
This starts the Flask development server on port 5000.

### Deployment
The project is configured for autoscale deployment using Gunicorn:
```bash
gunicorn --bind=0.0.0.0:5000 --reuse-port app:app
```

## Career Data
The career information is stored in-memory in the `app.py` file. Currently includes:
- **Technology & Software**: Software Engineer, Data Scientist, UX/UI Designer
- **Healthcare & Medicine**: Registered Nurse, Physical Therapist, Physician
- **Business & Finance**: Financial Analyst, Marketing Manager, Project Manager
- **Creative & Arts**: Graphic Designer, Content Writer, Video Producer

## Future Enhancements
Potential improvements could include:
- Database integration for dynamic career data
- Search functionality
- User accounts and saved careers
- Career assessment quiz
- More career categories and options
- Admin panel for content management
