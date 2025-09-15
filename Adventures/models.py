from django.db import models

# Create your models here.
class Post(models.Model):
    heading=models.CharField( max_length=50)
    contents=models.TextField()
    image=models.ImageField(upload_to='media/img',null=True)
    created_time=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.heading
    
    class Meta:
        db_table="Post"