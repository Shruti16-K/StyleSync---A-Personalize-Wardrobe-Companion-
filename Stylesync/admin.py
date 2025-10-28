from django.contrib import admin
from .models import profile
from .models import MakeupShade
# from import_export.admin import ImportExportModelAdmin

# Register your models here.

admin.site.register(profile)

admin.site.register(MakeupShade)

# @admin.register(MakeupShade)
# class MakeupShadeAdmin(ImportExportModelAdmin):
#     pass