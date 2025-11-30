from django.contrib import admin

from myapp.models import Announcement, Course, Trainer


# Register your models here.

admin.site.register(Trainer)
admin.site.register(Course)
admin.site.register(Announcement)
