from django.contrib import admin
from .models import Announcement, Attendance, Course, Enrollment, FeeRecord, Message, Scholarship, User

admin.site.register(User)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Attendance)
admin.site.register(Announcement)
admin.site.register(Message)
admin.site.register(FeeRecord)
admin.site.register(Scholarship)
