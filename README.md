# VSTech Academy

[![Tests](https://github.com/smartjef/vstech-academy/actions/workflows/tests.yml/badge.svg)](https://github.com/smartjef/vstech-academy/actions/workflows/tests.yml)
![Django 5.2 LTS](https://img.shields.io/badge/Django-5.2%20LTS-0C4B33)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)

An open-source learning platform built with Django. Tutors build courses from modules of text, video, images and
files; learners enrol, work through each module and come back to where they stopped. Sign-in works with email or with
Google, GitHub and Facebook.

![Home page](docs/screenshots/home.png)

| Courses by subject | A learner inside a course |
| --- | --- |
| ![Courses](docs/screenshots/courses.png) | ![Learner course](docs/screenshots/learner-course.png) |

| Learner dashboard | A tutor's courses |
| --- | --- |
| ![Learner dashboard](docs/screenshots/learner-dashboard.png) | ![Tutor courses](docs/screenshots/tutor-courses.png) |

## Features

- **For learners:** browse courses by subject, enrol, read and watch each module, see their courses on a dashboard.
- **For tutors:** create courses, add modules, add text, video (YouTube and Vimeo links), image and file lessons, and
  drag modules and lessons into order.
- **Accounts:** sign up with email and password, or with Google, GitHub or Facebook (django-allauth).
- **Roles:** tutors are people in the *Instructors* group; everyone else is a learner. A tutor can only change their
  own courses.

## Run it on your machine

You need Python 3.12 or newer.

```bash
git clone https://github.com/smartjef/vstech-academy.git
cd vstech-academy
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DJANGO_DEBUG=1           # Windows: set DJANGO_DEBUG=1
python manage.py migrate
python manage.py seed_demo --password "choose-a-password"
python manage.py runserver
```

Open <http://127.0.0.1:8000>. `seed_demo` adds three courses, a tutor (`amani`) and a learner (`chausiku`), both with
the password you chose. Every name in the demo is invented.

To use Django admin, run `python manage.py createsuperuser`. To make someone a tutor, open **Users → the person →
Groups** in admin and add **Instructors**.

## Settings

Settings that differ between machines come from environment variables; see [.env.example](.env.example).

| Variable | What it does |
| --- | --- |
| `DJANGO_DEBUG` | `1` on your own machine. Leave unset in production. |
| `DJANGO_SECRET_KEY` | Required when `DJANGO_DEBUG` is unset. Use a long random value and never commit it. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names the site answers to. Default `localhost,127.0.0.1`. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Your site's address with `https://`, for forms behind a proxy. |
| `DJANGO_DB_PATH` | Where the SQLite database lives. Default `db.sqlite3` in the project folder. |

Social sign-in needs an app at each provider; add its keys in Django admin under **Social applications**.

## Tests

```bash
DJANGO_DEBUG=1 python manage.py test
```

They run on every push and pull request (see the badge above).

## Project layout

| Folder | What is in it |
| --- | --- |
| `academy/` | Settings and the main URL routes |
| `course/` | Subjects, courses, modules, lessons, and the tutor screens |
| `students/` | Enrolment and the learner dashboard |
| `templates/` | Pages, including the sign-in pages |
| `static/` | Styles, scripts and pictures |

## Contributing

Questions and ideas are welcome in [Discussions](https://github.com/smartjef/vstech-academy/discussions); bugs go in
[Issues](https://github.com/smartjef/vstech-academy/issues). See [CONTRIBUTING.md](CONTRIBUTING.md) for how to send a
change. If the project helps you, a star helps others find it.

## License

[MIT](LICENSE)

## Contact
Email: admin@vs-academy.tech
Phone: [+254795067776](tel:+254795067776)
website: [vs-academy.tech](https://vs-academy.tech)
