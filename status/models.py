from django.db import models

# Create your models here.
class userdata(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveBigIntegerField()
    address = models.CharField(max_length=100)
    phone = models.BigIntegerField()

    def __str__(self):
        return self.name

class Status(models.Model):
    title = models.CharField(max_length=100)
    sub_title = models.CharField(max_length=100)
    description = models.TextField()
    upload_time = models.DateTimeField(auto_now_add=True)
    img = models.ImageField(null=True,blank=True)
    user = models.ForeignKey(userdata,related_name='user',on_delete=models.CASCADE)

    def __str__(self):
        return self.title