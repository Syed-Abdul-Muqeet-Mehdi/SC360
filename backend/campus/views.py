from django.db.models import Count, Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Announcement, Attendance, Course, Enrollment, FeeRecord, Message, Scholarship, User
from .permissions import IsAdmin, IsAdminOrReadOnly, IsTeacherAdminOrReadOnly, IsTeacherOrAdmin
from .serializers import (
    AnnouncementSerializer,
    AttendanceSerializer,
    CourseSerializer,
    EnrollmentSerializer,
    FeeRecordSerializer,
    LoginSerializer,
    MessageSerializer,
    ScholarshipSerializer,
    UserSerializer,
)


class HealthView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"status": "ok", "service": "smart-campus-360-api"})


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data)


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        base = {
            "users": User.objects.count(),
            "courses": Course.objects.count(),
            "enrollments": Enrollment.objects.count(),
            "attendance_total": Attendance.objects.count(),
            "announcements": Announcement.objects.count(),
            "messages": Message.objects.count(),
            "fees_due": FeeRecord.objects.filter(paid=False).count(),
            "scholarships_approved": Scholarship.objects.filter(approved=True).count(),
            "students_by_semester": list(Enrollment.objects.values("semester").annotate(total=Count("id"))),
        }

        if request.user.role == "student":
            student_enrollments = Enrollment.objects.filter(student=request.user)
            present_count = Attendance.objects.filter(enrollment__in=student_enrollments, present=True).count()
            total_count = Attendance.objects.filter(enrollment__in=student_enrollments).count()
            base["student"] = {
                "enrollments": student_enrollments.count(),
                "attendance_percentage": round((present_count / total_count) * 100, 2) if total_count else 0,
                "due_fees": FeeRecord.objects.filter(student=request.user, paid=False).count(),
            }

        return Response(base)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("id")
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("teacher").all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.select_related("student", "course").all()
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related("enrollment", "enrollment__student", "enrollment__course").all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]


class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.select_related("created_by").all()
    serializer_class = AnnouncementSerializer
    permission_classes = [IsAuthenticated, IsTeacherAdminOrReadOnly]

    def get_queryset(self):
        if self.request.user.role == "admin":
            return self.queryset
        return self.queryset.filter(target_role__in=["", self.request.user.role])

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.select_related("sender", "recipient").all()
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return self.queryset.filter(Q(recipient=user) | Q(sender=user)).distinct()

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)


class FeeRecordViewSet(viewsets.ModelViewSet):
    queryset = FeeRecord.objects.select_related("student").all().order_by("id")
    serializer_class = FeeRecordSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_queryset(self):
        if self.request.user.role == "student":
            return self.queryset.filter(student=self.request.user)
        return self.queryset


class ScholarshipViewSet(viewsets.ModelViewSet):
    queryset = Scholarship.objects.select_related("student").all()
    serializer_class = ScholarshipSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_queryset(self):
        if self.request.user.role == "student":
            return self.queryset.filter(student=self.request.user)
        return self.queryset

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated, IsAdmin])
    def approve(self, request, pk=None):
        scholarship = self.get_object()
        scholarship.approved = True
        scholarship.save(update_fields=["approved"])
        return Response({"status": "approved"})
