import json

from django.contrib.auth.models import Group, User
from django.test import Client, TestCase
from django.urls import reverse

from .models import Course, Module, Subject


class CourseAccessTests(TestCase):
    """Who may build and change courses. Every person here is invented."""

    @classmethod
    def setUpTestData(cls):
        cls.subject = Subject.objects.create(title='Mathematics', slug='mathematics')
        cls.tutor = User.objects.create_user('amani', 'amani@example.test', 'not-a-real-password-1')
        cls.tutor.groups.add(Group.objects.get(name='Instructors'))
        cls.other_tutor = User.objects.create_user('baraka', 'baraka@example.test', 'not-a-real-password-2')
        cls.other_tutor.groups.add(Group.objects.get(name='Instructors'))
        cls.learner = User.objects.create_user('chausiku', 'chausiku@example.test', 'not-a-real-password-3')
        cls.course = Course.objects.create(owner=cls.tutor, subject=cls.subject, title='Algebra', slug='algebra', price=0, overview='Equations.')
        cls.module = Module.objects.create(course=cls.course, title='Linear equations', description='')

    def test_a_visitor_is_sent_to_sign_in_not_shown_an_error(self):
        for url in (reverse('course_create'), reverse('course_module_update', args=[self.course.id]),
                    reverse('module_content_list', args=[self.module.id]), reverse('student_course_detail', args=[self.course.id])):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302, url)
            self.assertIn('/accounts/login/', response['Location'])

    def test_an_instructor_may_create_a_course_and_a_learner_may_not(self):
        self.client.force_login(self.tutor)
        self.assertEqual(self.client.get(reverse('course_create')).status_code, 200)
        self.client.force_login(self.learner)
        self.assertEqual(self.client.get(reverse('course_create')).status_code, 403)

    def test_a_tutor_cannot_change_another_tutors_course(self):
        self.client.force_login(self.other_tutor)
        self.assertEqual(self.client.get(reverse('course_edit', args=[self.course.id])).status_code, 404)
        self.assertEqual(self.client.get(reverse('course_module_update', args=[self.course.id])).status_code, 404)

    def test_only_enrolled_learners_see_a_course_and_a_course_without_modules_opens(self):
        empty = Course.objects.create(owner=self.tutor, subject=self.subject, title='Geometry', slug='geometry', price=0, overview='Shapes.')
        self.client.force_login(self.learner)
        self.assertEqual(self.client.get(reverse('student_course_detail', args=[empty.id])).status_code, 404)
        self.client.post(reverse('student_enroll_course'), {'course': empty.id})
        self.assertEqual(self.client.get(reverse('student_course_detail', args=[empty.id])).status_code, 200)

    def test_reordering_needs_the_csrf_token(self):
        guarded = Client(enforce_csrf_checks=True)
        guarded.force_login(self.tutor)
        body = json.dumps({str(self.module.id): 3})
        self.assertEqual(guarded.post(reverse('module_order'), body, content_type='application/json').status_code, 403)
        self.client.force_login(self.tutor)
        self.assertEqual(self.client.post(reverse('module_order'), body, content_type='application/json').status_code, 200)
        self.module.refresh_from_db()
        self.assertEqual(self.module.order, 3)

    def test_a_learner_sees_the_lesson_text(self):
        from .models import Content, Text
        Content.objects.create(module=self.module, item=Text.objects.create(owner=self.tutor, title='Intro', content='Solve 2x = 4.'))
        self.course.students.add(self.learner)
        self.client.force_login(self.learner)
        self.assertContains(self.client.get(reverse('student_course_detail', args=[self.course.id])), 'Solve 2x = 4.')

    def test_a_video_lesson_shows_its_player(self):
        from .models import Content, Video
        Content.objects.create(module=self.module, item=Video.objects.create(owner=self.tutor, title='Walkthrough', url='https://www.youtube.com/watch?v=aqz-KE-bpKQ'))
        self.course.students.add(self.learner)
        self.client.force_login(self.learner)
        self.assertContains(self.client.get(reverse('student_course_detail', args=[self.course.id])), 'youtube.com/embed/aqz-KE-bpKQ')
