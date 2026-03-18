from django.contrib import admin
from .models import Book

# Register your models here.

class BookAdmin(admin.ModelAdmin):
    list_display = ('serial_no', 'book_name', 'author_name', 'released_year', 'country')

admin.site.register(Book, BookAdmin)
