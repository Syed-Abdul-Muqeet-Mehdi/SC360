from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Announcement, Course, FeeRecord


class AuthAndUserTests(APITestCase):
    def setUp(self):
        self.user_model = get_user_model()
        self.admin = self.user_model.objects.create_user(
            username="admin1", password="pass1234", role="admin", email="admin@example.com"
        )
        self.teacher = self.user_model.objects.create_user(
            username="teacher1", password="pass1234", role="teacher", email="teacher@example.com"
        )
        self.student = self.user_model.objects.create_user(
            username="student1", password="pass1234", role="student", email="student@example.com"
        )

    def test_health_endpoint(self):
        response = self.client.get(reverse("health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["status"], "ok")

    def test_login_returns_token_and_role(self):
        response = self.client.post(reverse("login"), {"username": "admin1", "password": "pass1234"}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("token", response.data)
        self.assertEqual(response.data["role"], "admin")

    def test_profile_endpoint(self):
        token, _ = Token.objects.get_or_create(user=self.student)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "student1")


class PermissionTests(APITestCase):
    def setUp(self):
        self.user_model = get_user_model()
        self.admin = self.user_model.objects.create_user(username="admin2", password="pass1234", role="admin")
        self.teacher = self.user_model.objects.create_user(username="teacher2", password="pass1234", role="teacher")
        self.student = self.user_model.objects.create_user(username="student2", password="pass1234", role="student")

    def test_student_cannot_create_course(self):
        token, _ = Token.objects.get_or_create(user=self.student)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            "/api/courses/",
            {"code": "CS101", "title": "Intro", "teacher": self.teacher.id},
            format="json",
        )
        self.assertEqual(response.status_code, 403)

    def test_teacher_can_create_course(self):
        token, _ = Token.objects.get_or_create(user=self.teacher)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            "/api/courses/",
            {"code": "CS102", "title": "Data Structures", "teacher": self.teacher.id},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Course.objects.count(), 1)

    def test_announcement_sets_created_by(self):
        token, _ = Token.objects.get_or_create(user=self.admin)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            "/api/announcements/",
            {"title": "Exam Update", "body": "Midterm schedule released", "target_role": "student"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        announcement = Announcement.objects.get()
        self.assertEqual(announcement.created_by, self.admin)

    def test_student_cannot_create_fee_record(self):
        token, _ = Token.objects.get_or_create(user=self.student)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            "/api/fees/",
            {"student": self.student.id, "month": "Jan", "amount": "5000.00", "paid": False},
            format="json",
        )
        self.assertEqual(response.status_code, 403)

    def test_admin_can_create_fee_record(self):
        token, _ = Token.objects.get_or_create(user=self.admin)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            "/api/fees/",
            {"student": self.student.id, "month": "Jan", "amount": "5000.00", "paid": False},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(FeeRecord.objects.count(), 1)
