from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from pytils.translit import slugify


# class Post(models.Model):
#     title = models.CharField(max_length=30)
#     content = models.TextField()
#     date_posted = models.DateTimeField(default=timezone.now)
#     author = models.ForeignKey(User, on_delete=models.CASCADE)
       


class test(models.Model):
    title = models.CharField(max_length=30)
    name = models.TextField()
    slug = models.SlugField(max_length=100, unique=True, db_index=True, blank=True)
    date_posted = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    


    class Meta:
        ordering = ['-date_posted']
        


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)



