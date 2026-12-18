"""Fills an empty database with an invented tutor, learner, subjects and courses, so the site can be tried at once.

    python manage.py seed_demo --password "a password you choose"

Signs in: tutor "amani" (in the Instructors group) and learner "chausiku", both with that password. Every name and
address is invented (example.test). Running it again changes nothing that already exists.
"""
from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand, CommandError

from course.models import Content, Course, Module, Subject, Text

COURSES = [
    ('Web development', 'web-development', 'HTML Essentials', 'html-essentials', 'courses/course1.png',
     'Build your first web page: structure, links, images and forms.',
     [('Your first page', 'Every page starts with <html>, a <head> and a <body>. Write one and open it in your browser.'),
      ('Links and images', 'Use <a href> to link pages and <img src alt> for pictures. Always describe a picture in alt.')]),
    ('Web development', 'web-development', 'CSS for Beginners', 'css-for-beginners', 'courses/course2.png',
     'Colours, spacing and layout with Flexbox and Grid.',
     [('Selectors', 'A selector picks the elements a rule styles: p, .note, #menu.'),
      ('Flexbox', 'display: flex lines children up in a row; gap spaces them out.')]),
    ('Programming', 'programming', 'Python Programming', 'python-programming', 'courses/course3.png',
     'Variables, loops and functions, with small exercises in each module.',
     [('Variables', 'A variable names a value: total = 3 + 4.'),
      ('Loops', 'for n in range(3): print(n) prints 0, 1 and 2.'),
      ('Functions', 'def greet(name): return f"Hello, {name}" — call it as greet("Amani").')]),
]


class Command(BaseCommand):
    help = 'Adds an invented tutor, learner and three courses for trying the site.'

    def add_arguments(self, parser):
        parser.add_argument('--password', required=True, help='The password both demo accounts get.')

    def handle(self, *args, password, **options):
        if len(password) < 10:
            raise CommandError('Choose a password of at least 10 characters.')
        tutor = self.person('amani', 'Amani', 'Tutor', password)
        tutor.groups.add(Group.objects.get(name='Instructors'))
        learner = self.person('chausiku', 'Chausiku', 'Learner', password)
        for subject_title, subject_slug, title, slug, image, overview, modules in COURSES:
            subject, _ = Subject.objects.get_or_create(slug=subject_slug, defaults={'title': subject_title})
            course, made = Course.objects.get_or_create(slug=slug, defaults={
                'owner': tutor, 'subject': subject, 'title': title, 'image': image, 'price': 0, 'overview': overview})
            if not made:
                continue
            for module_title, text in modules:
                module = Module.objects.create(course=course, title=module_title, description='')
                Content.objects.create(module=module, item=Text.objects.create(owner=tutor, title=module_title, content=text))
            if slug != 'css-for-beginners':
                course.students.add(learner)
        self.stdout.write(self.style.SUCCESS('Demo ready: tutor "amani", learner "chausiku".'))

    @staticmethod
    def person(username, first, last, password):
        user, made = User.objects.get_or_create(username=username, defaults={
            'first_name': first, 'last_name': last, 'email': f'{username}@example.test'})
        if made:
            user.set_password(password)
            user.save()
        return user
