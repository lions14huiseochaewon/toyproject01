from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'username', 'college', 'phone', 'role', 'is_staff')
    list_filter = ('college', 'role', 'is_staff')
    search_fields = ('email', 'username', 'phone')

# Register your models here.
