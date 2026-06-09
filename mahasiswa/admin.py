from django.contrib import admin
from .models import Mahasiswa

class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('nim', 'nama', 'programstudi')

admin.site.register(Mahasiswa, MahasiswaAdmin)