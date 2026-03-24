from django.contrib.auth.models import User
from django.db import models
from django.utils.text import slugify


# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(null=True, blank=True, unique=True, max_length=300)
    context = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.ManyToManyField(Tag)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f'{self.author} - {self.title}'

    def save(self, *args, **kwargs):
        base_slug = slugify(self.title)
        slug = base_slug

        count = 1
        while Article.objects.exclude(id=self.id).filter(slug=slug).exists():
            slug = f'{base_slug}-{count}'
            count += 1

        self.slug = slug