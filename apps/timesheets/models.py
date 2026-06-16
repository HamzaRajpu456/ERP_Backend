from django.db import models
from django.conf import settings
import uuid

# Create your models here.

class TimeSheet(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = 'timesheets')
    description = models.TextField(blank = True)
    project_name = models.CharField(max_length = 50, blank = True)
    start_time = models.DateTimeField(null = True, blank = True)
    end_time = models.DateTimeField(null = True, blank = True) 
    is_running = models.BooleanField(default = False)
    work_date = models.DateField()
    totel_duration = models.IntegerField(null = True, blank = True)


    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)


    class Meta:

        ordering = ['-work_date', '-start_time']



    def __str__(self):
        return f"{self.work_date}   {self.description}  {self.project_name}  {self.totel_duration}"
    

    
    def calculate_duration(self):

        if self.start_time and self.end_time:
            diff = self.end_time - self.start_time

            self.totel_duration = int(diff.total_seconds() // 60)


    
    def save(self, *args, **kwargs):

        self.calculate_duration()
        super().save(*args, **kwargs)




    

