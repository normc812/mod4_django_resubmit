## copied from https://tutorial.djangogirls.org/en/django_models/
# Explanation of models.py (Django blog Post model)
#
# This is a Django model that defines a blog post.
# Django uses it to create a database table and to read and write posts.
# It matches the Django Girls tutorial blog.

from django.conf import settings  # gives access to project settings; used to find the user model
from django.db import models  # Django's ORM module; model classes and field types come from it
from django.utils import timezone  # time-zone-aware date and time helpers


# class Post(models.Model) creates a Post table; each attribute is a column.
class Post(models.Model):
    # author: foreign key to the user model (settings.AUTH_USER_MODEL).
    # Each post belongs to one user, and one user can have many posts.
    # on_delete=models.CASCADE: deleting a user also deletes all of their posts.
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # title: short text field limited to 200 characters.
    title = models.CharField(max_length=200)

    # text: long text field with no length limit; holds the post body.
    text = models.TextField()

    # created_date: date and time defaulting to the current time when the post is created.
    # timezone.now is passed without parentheses so it is evaluated at save time.
    # timezone.now() would be evaluated once, when the code loads.
    created_date = models.DateTimeField(default=timezone.now)

    # published_date: optional; blank=True lets forms leave it empty.
    # null=True lets the database store NULL.
    # An empty value means the post is still a draft.
    published_date = models.DateTimeField(blank=True, null=True)

    # publish(): sets published_date to the current time and saves the post.
    # Calling post.publish() moves a draft to published.
    def publish(self):
        self.published_date = timezone.now()
        self.save()

    # __str__(): returns the post's title.
    # Shown in the admin site, the Django shell and anywhere the object is printed.
    def __str__(self):
        return self.title
    
    def publish(self):
        # Set the published date to the current date and time
        self.published_date = timezone.now()
        # Save the change to the database
        self.save()


# Usage:
# After adding this code, run: python manage.py makemigrations
# Then run: python manage.py migrate   (this creates the table)
# Create a post in the shell:
#   post = Post.objects.create(author=some_user, title="Hello", text="First post")
#   post.publish()
# Query only published posts:
#   Post.objects.filter(published_date__lte=timezone.now())   