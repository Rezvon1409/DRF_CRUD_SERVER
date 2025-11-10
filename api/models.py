from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField(null=True, blank=True)
    create_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title
