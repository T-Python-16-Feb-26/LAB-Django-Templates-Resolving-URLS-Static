# GoogleSearch

A Django project that recreates the Google homepage and Terms of Service page using Django templates and static files.

# Features
- Google home page UI
- Terms of Service page
- Search bar connected to Serper API to display live search results
- Dynamic URLs
- Template inheritance using base.html
- Static files (CSS, images, icons)
- Google Fonts and Google Icons

The search feature uses Serper API to fetch real-time search results based on the user query.

# Technologies Used
- Python
- Django
- HTML / CSS
- Serper Search API

# Project Structure


GoogleSearch/
│
├── core/
│   ├── static/
│   │   ├── css/
│   │   └── images/
│   ├── templates/core/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── results.html
│   │   └── terms.html
│   ├── views.py
│   └── urls.py
│
├── GoogleSearch/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── manage.py
└── README.md
