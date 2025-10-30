from django.contrib import admin
from .models import User, Event, Ticket, Notification
from django.contrib.auth.admin import UserAdmin

admin.site.register(User, UserAdmin)
admin.site.register(Event)
admin.site.register(Ticket)
admin.site.register(Notification)