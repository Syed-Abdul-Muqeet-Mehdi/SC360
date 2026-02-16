from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from campus.views import (
    AttendanceViewSet,
    CourseViewSet,
    DashboardStatsView,
    EnrollmentViewSet,
    FeeRecordViewSet,
    HealthView,
    LoginView,
    MessageViewSet,
    ProfileView,
    ScholarshipViewSet,
    UserViewSet,
    AnnouncementViewSet,
)

router = DefaultRouter()
router.register(r"users", UserViewSet, basename="user")
router.register(r"courses", CourseViewSet, basename="course")
router.register(r"enrollments", EnrollmentViewSet, basename="enrollment")
router.register(r"attendance", AttendanceViewSet, basename="attendance")
router.register(r"announcements", AnnouncementViewSet, basename="announcement")
router.register(r"messages", MessageViewSet, basename="message")
router.register(r"fees", FeeRecordViewSet, basename="fee")
router.register(r"scholarships", ScholarshipViewSet, basename="scholarship")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", HealthView.as_view(), name="health"),
    path("api/login/", LoginView.as_view(), name="login"),
    path("api/me/", ProfileView.as_view(), name="profile"),
    path("api/dashboard/", DashboardStatsView.as_view(), name="dashboard"),
    path("api/", include(router.urls)),
]
