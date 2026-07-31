from django.db import models

# Create your models here.
class Language(models.Model):
    name = models.CharField(max_length =100) 
    dialect = models.CharField(max_length =100, blank =True)
    description = models.TextField(blank =True)

    def __str__(self):
        return self.name

class clip(models.Model):
    CATEGORY_CHOICES = [
        ('proverb', 'Proverb'),
        ('story', 'Folk Story'),
        ('song', 'Song'),
        ('pronunciation', 'Pronunciation Guide'),
    ]
    MEDIA_TYPE_CHOICES = [
        ('audio', 'Audio'),
        ('video', 'Video'),
    ]

    title = models.CharField(max_length=200)
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name='clips')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES)
    media_file = models.FileField(upload_to='clips/%Y/%m/')
    transcript = models.TextField(blank=True)
    translation = models.TextField(blank=True)
    contributor_name = models.CharField(max_length=100, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)
 
    def __str__(self):
        return f"{self.title} ({self.language.name})"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return f"{self.name} <{self.email}>"