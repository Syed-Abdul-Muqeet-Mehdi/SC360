from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        TEACHER = "teacher", "Teacher"
        STUDENT = "student", "Student"

    role = models.CharField(max_length=20, choices=Role.choices)
    email_verified = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.username} ({self.role})"


class Course(models.Model):
    code = models.CharField(max_length=16, unique=True)
    title = models.CharField(max_length=255)
    teacher = models.ForeignKey(User, on_delete=models.PROTECT, related_name="courses")

    class Meta:
        ordering = ["code"]

    def __str__(self) -> str:
        return f"{self.code} - {self.title}"


class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    semester = models.CharField(max_length=20)

    class Meta:
        unique_together = ("student", "course", "semester")
        ordering = ["semester", "course__code"]

    def __str__(self) -> str:
        return f"{self.student.username} - {self.course.code} ({self.semester})"


class Attendance(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name="attendance_records")
    session_date = models.DateField()
    present = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["enrollment", "session_date"], name="unique_attendance_session"),
        ]
        ordering = ["-session_date"]


class Announcement(models.Model):
    title = models.CharField(max_length=255)
    body = models.TextField()
    target_role = models.CharField(max_length=20, choices=User.Role.choices, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name="announcements")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="received_messages")
    body = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-sent_at"]


class FeeRecord(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="fee_records")
    month = models.CharField(max_length=10)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "month"], name="unique_student_fee_month"),
        ]


class Scholarship(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="scholarships")
    title = models.CharField(max_length=100)
    percentage = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    approved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-approved", "title"]
