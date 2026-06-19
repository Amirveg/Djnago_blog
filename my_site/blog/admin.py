from django.contrib import admin
from .models import test
# admin.site.register(Post)
admin.site.register(test)

# @admin.register(test)
# class testadmin(admin.ModelAdmin):
#     prepopulated_fields = {'slug':('title',)}