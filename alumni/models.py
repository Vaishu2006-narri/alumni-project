from django.db import models
class Alumni(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    graduation_year = models.IntegerField()
    company = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    STATUS_CHOICES = [
        ('Working', 'Working'),
        ('Higher Studies', 'Higher Studies'),
        ('Entrepreneur', 'Entrepreneur'),
    ]

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Working')
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)

    def __str__(self):
        return self.name
class Message(models.Model):
    sender = models.CharField(max_length=100)
    receiver = models.CharField(max_length=100)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} → {self.receiver}"