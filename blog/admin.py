from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_date")
    search_fields = ("title", "text")
    
# Explanation of admin.py (registers the Post model with the Django admin site)
#
# This code makes the Post model show up in Django's built-in admin site.
# Once registered, you can create, edit and delete posts in the browser.

# admin.site.register(Post) tells the admin site to manage Post objects.
# Django builds a default list page, add form and edit form from the model's fields.
# admin.site.register(Post)

# What you'll see:
# Start the server with: python manage.py runserver
# Go to /admin/ and log in as a superuser (create one with: python manage.py createsuperuser)
# A "Posts" section will appear.
# The list page displays each post using its __str__ method, so you'll see the titles.
# The add and edit forms include author, title, text, created_date and published_date.
# Because published_date has blank=True, you can leave it empty to keep a post as a draft.
# Without this registration, the model works in code and the shell, but not in the admin site.

# Customizing it (use in place of admin.site.register(Post), not in addition to it):
# Using both raises an AlreadyRegistered error.
#
# @admin.register(Post)
# class PostAdmin(admin.ModelAdmin):
#     list_display = ("title", "author", "published_date")
#     search_fields = ("title", "text")    