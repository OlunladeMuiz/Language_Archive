from django.contrib import admin
from .models import Language, clip, ContactMessage
# Register your models here.

admin.site.register(Language)
admin.site.register(ContactMessage)

@admin.register(clip)
class ClipAdmin(admin.ModelAdmin):
    list_display = ('title', 'language', 'category', 'approved', 'uploaded_at')