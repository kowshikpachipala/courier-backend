from django.db import models

class Courier(models.Model):
    tracking_id = models.CharField(max_length=100)
    sender_name = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.tracking_id
