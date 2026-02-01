from django.db import models

# Create your models here.
class Taskmodel(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField(default="")
    is_delete=models.BooleanField(default=False)

    class Meta:
        db_table="TaskModel"

    def __str__(self):
        return self.title
    
class CompleteModel(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField(default="")

    class Meta:
        db_table="Complete_table"

    def __str__(self):
        return self.title
