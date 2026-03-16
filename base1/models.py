from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=125)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    joined = models.DateTimeField(auto_now_add=True)
    portrait = models.ImageField(blank=True, null=True, upload_to='thumbnails/')  
    isman = models.BooleanField(default=False)                                    
    sallery = models.FloatField(default=0.0)                                      
    age = models.IntegerField(default=0)                                          
    personalpage = models.URLField(blank=True)                                    

    def __str__(self):
        return self.name