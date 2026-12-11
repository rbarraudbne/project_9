from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Contributor(models.Model):
    name = models.CharField(max_length=200)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=255)

class Issue(models.Model):
    title = models.CharField(max_length=255)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    status_choices = {
        0: "created",
        1: "In progress",
        2: "In review",
        3: "Done",
    }
    status = models.IntegerField(choices=status_choices, default=0)
    user_assigned = models.ManyToManyField(User, related_name="issues")