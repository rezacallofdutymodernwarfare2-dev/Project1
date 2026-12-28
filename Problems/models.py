from django.db import models

# Create your models here.
class Problem(models.Model):
    name = models.CharField(max_length=200 , unique=True)
    
    description = models.TextField()
    
    symptoms = models.TextField()
    
    common_causes = models.TextField()
    
    severity = models.CharField(max_length=150)
    
    prevention = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name