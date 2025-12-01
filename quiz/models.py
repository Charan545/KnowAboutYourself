from django.db import models

class Question(models.Model):
    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    thrill_score = models.IntegerField(default=0)   # Thriller / Adventure
    comfort_score = models.IntegerField(default=0)  # Comfort / Safe
    balanced_score = models.IntegerField(default=0) # Balanced / Curious


    def __str__(self):
        return self.text
