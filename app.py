from flask import Flask, render_template, request
import os

app = Flask(__name__)

career_data = {
    'technology': {
        'name': 'Technology & Software',
        'careers': [
            {
                'title': 'Software Engineer',
                'description': 'Design, develop, and maintain software applications',
                'skills': ['Programming', 'Problem Solving', 'Teamwork'],
                'education': "Bachelor's degree in Computer Science or related field",
                'salary': '$80,000 - $150,000+'
            },
            {
                'title': 'Data Scientist',
                'description': 'Analyze complex data to help companies make better decisions',
                'skills': ['Python/R', 'Statistics', 'Machine Learning'],
                'education': "Bachelor's or Master's in Data Science, Statistics, or Computer Science",
                'salary': '$90,000 - $160,000+'
            },
            {
                'title': 'UX/UI Designer',
                'description': 'Create user-friendly and visually appealing digital experiences',
                'skills': ['Design Tools', 'User Research', 'Prototyping'],
                'education': "Bachelor's in Design, HCI, or related field",
                'salary': '$70,000 - $130,000+'
            }
        ]
    },
    'healthcare': {
        'name': 'Healthcare & Medicine',
        'careers': [
            {
                'title': 'Registered Nurse',
                'description': 'Provide patient care and support in medical settings',
                'skills': ['Patient Care', 'Communication', 'Medical Knowledge'],
                'education': "Bachelor's of Science in Nursing (BSN)",
                'salary': '$60,000 - $100,000+'
            },
            {
                'title': 'Physical Therapist',
                'description': 'Help patients recover from injuries and improve mobility',
                'skills': ['Anatomy', 'Rehabilitation', 'Patient Care'],
                'education': "Doctor of Physical Therapy (DPT) degree",
                'salary': '$70,000 - $110,000+'
            },
            {
                'title': 'Physician',
                'description': 'Diagnose and treat illnesses and medical conditions',
                'skills': ['Medical Expertise', 'Critical Thinking', 'Empathy'],
                'education': "Medical degree (MD or DO) + Residency",
                'salary': '$150,000 - $400,000+'
            }
        ]
    },
    'business': {
        'name': 'Business & Finance',
        'careers': [
            {
                'title': 'Financial Analyst',
                'description': 'Analyze financial data and provide investment recommendations',
                'skills': ['Financial Modeling', 'Excel', 'Analysis'],
                'education': "Bachelor's in Finance, Economics, or Accounting",
                'salary': '$65,000 - $120,000+'
            },
            {
                'title': 'Marketing Manager',
                'description': 'Develop and execute marketing strategies for products/services',
                'skills': ['Strategy', 'Communication', 'Analytics'],
                'education': "Bachelor's in Marketing or Business",
                'salary': '$70,000 - $140,000+'
            },
            {
                'title': 'Project Manager',
                'description': 'Lead and coordinate projects to achieve business goals',
                'skills': ['Leadership', 'Organization', 'Communication'],
                'education': "Bachelor's degree + PMP certification (preferred)",
                'salary': '$75,000 - $130,000+'
            }
        ]
    },
    'creative': {
        'name': 'Creative & Arts',
        'careers': [
            {
                'title': 'Graphic Designer',
                'description': 'Create visual content for brands and media',
                'skills': ['Adobe Creative Suite', 'Creativity', 'Typography'],
                'education': "Bachelor's in Graphic Design or Fine Arts",
                'salary': '$45,000 - $85,000+'
            },
            {
                'title': 'Content Writer',
                'description': 'Write engaging content for websites, blogs, and marketing',
                'skills': ['Writing', 'SEO', 'Research'],
                'education': "Bachelor's in English, Journalism, or Communications",
                'salary': '$40,000 - $80,000+'
            },
            {
                'title': 'Video Producer',
                'description': 'Plan, shoot, and edit video content',
                'skills': ['Video Editing', 'Storytelling', 'Production'],
                'education': "Bachelor's in Film, Media, or Communications",
                'salary': '$50,000 - $100,000+'
            }
        ]
    }
}

@app.route('/')
def index():
    return render_template('index.html', categories=career_data)

@app.route('/category/<category_id>')
def category(category_id):
    if category_id in career_data:
        return render_template('category.html', 
                             category=career_data[category_id],
                             category_id=category_id)
    return "Category not found", 404

@app.route('/career/<category_id>/<int:career_index>')
def career_detail(category_id, career_index):
    if category_id in career_data:
        careers = career_data[category_id]['careers']
        if 0 <= career_index < len(careers):
            return render_template('career_detail.html',
                                 career=careers[career_index],
                                 category_name=career_data[category_id]['name'])
    return "Career not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
