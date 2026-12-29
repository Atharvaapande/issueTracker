from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100,null=False)

class Issue(models.Model):
    name = models.CharField(max_length=200,null=False)
    description = models.TextField(null=True)
    assigneed_user = models.ForeignKey("User",on_delete=models.PROTECT,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)