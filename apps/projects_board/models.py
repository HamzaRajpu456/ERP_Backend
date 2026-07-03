from django.db import models
from django.conf import settings
import uuid
from django.db import transaction


# Create your models here.


class Board(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    name = models.CharField(max_length = 50)
    description = models.TextField(blank = True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, related_name = 'created_boards')
    members = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name = 'boards')
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)


    def __str__(self):
        return self.name
           



class BoardMember(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    board = models.ForeignKey(Board, on_delete = models.CASCADE, related_name = 'board_members')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = 'board_memberships')    
    
    ROLE_CHOICES = [
        
        ('admin',  'Admin'),
        ('member', 'Member'),
    
    ]
    
    role = models.CharField(max_length = 20, choices = ROLE_CHOICES, default = 'member')  
    joined_at = models.DateTimeField(auto_now_add = True)
  

    class Meta:

        unique_together = ['board', 'user']


    def __str__(self):
        return f"{self.user.email}   {self.board.name}   {self.role}"




class BoardColumn(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    board = models.ForeignKey(Board, on_delete = models.CASCADE, related_name = 'columns')
    name = models.CharField(max_length = 100) 
    color = models.CharField(max_length = 20, blank=True, default = 'gray')

    STATUS_CHOICES = [

        ('todo', 'TODO'),
        ('in_progress','In Progress'),
        ('blocked', 'Blocked'),
        ('under_review', 'Under Review'),
        ('ready_for_qa', 'Ready for QA'),
        ('qa_in_progress', 'QA in Progress'),
        ('ready_to_deploy', 'Ready to Deploy'),
        ('deploy_to_production', 'Deploy to Production'),
        ('done', 'Done'),

    ]

    status = models.CharField(max_length = 30, choices = STATUS_CHOICES,  null = True, blank = True)
    position = models.IntegerField(default = 0)
    created_at = models.DateTimeField(auto_now_add = True)


    class Meta:
        
        ordering = ['position']
        unique_together = ['board', 'status']


    
    def __str__(self):
        return f"{self.board.name}  {self.name}"
    




class Ticket(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    board = models.ForeignKey(Board, on_delete = models.CASCADE, related_name = 'tickets')
    column = models.ForeignKey(BoardColumn, on_delete = models.SET_NULL, null = True, related_name = 'tickets')
    ticket_number = models.CharField(max_length = 20, blank = True, unique = True)
    title = models.CharField(max_length = 255)
    description = models.TextField(blank = True)


    STATUS_CHOICES = [

        ('todo', 'TODO'),
        ('in_progress','In Progress'),
        ('blocked', 'Blocked'),
        ('under_review', 'Under Review'),
        ('ready_for_qa', 'Ready for QA'),
        ('qa_in_progress', 'QA in Progress'),
        ('ready_to_deploy', 'Ready to Deploy'),
        ('deploy_to_production', 'Deploy to Production'),
        ('done', 'Done'),

    ]

    status = models.CharField(max_length = 30, choices = STATUS_CHOICES, default = 'todo')

    PRIORITY_CHOICES = [
        
        ('low',     'Low'),
        ('lowest',  'Lowest'),
        ('medium',  'Medium'),
        ('high',    'High'),
        ('highest', 'Highest'),
    
    ]

    priority = models.CharField(max_length = 10, choices = PRIORITY_CHOICES, default = 'medium')

    TYPE_CHOICES = [

        ('bug',     'Bug'),
        ('feature', 'Feature'),
        ('task',    'Task'),
        ('story',   'Story'),
        ('epic',    'Epic'),
        ('subtask', 'Subtask'),


    ]

    ticket_type = models.CharField(max_length = 20, choices = TYPE_CHOICES, default = 'task')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, blank = True, related_name = 'assigned_tickets')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, related_name = 'created_tickets')
    updated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, blank = True, related_name = 'updated_tickets')
    due_date = models.DateField(null = True, blank = True)
    position = models.IntegerField(default = 0)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)

    
    class Meta:

        ordering = ['position', '-created_at']


    
    def __str__(self):
        return f"{self.ticket_number}  {self.title}"
    


    def save(self, *args, **kwargs):
        
        if self.status and self.board_id:
            try:
                
                self.column = BoardColumn.objects.get(board = self.board, status = self.status)

            except BoardColumn.DoesNotExist:
                pass

        if not self.ticket_number:

            with transaction.atomic():
               
                count  = Ticket.objects.select_for_update().filter(board = self.board).count()
                prefix = self.board.name[:2].upper()
                self.ticket_number = f"{prefix}-{count + 1}"
                super().save(*args, **kwargs)
        else:
            
            super().save(*args, **kwargs)   




class TicketAttachment(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    ticket = models.ForeignKey(Ticket, on_delete = models.CASCADE, related_name = 'attachments')
    file_url    = models.URLField()
    file_name   = models.CharField(max_length = 255)
    
    FILE_TYPE_CHOICES = [

        ('image',    'Image'),
        ('pdf',      'PDF'),
        ('document', 'Document'),
        ('other',    'Other'),

    ]

    file_type = models.CharField(max_length = 20, choices = FILE_TYPE_CHOICES, default = 'image')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True)
    uploaded_at = models.DateTimeField(auto_now_add = True)
 

    def __str__(self):
        return f"{self.file_name}  {self.ticket.ticket_number}"
    


class SubTask(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    ticket = models.ForeignKey(Ticket, on_delete = models.CASCADE, related_name = 'subtasks')    
    title = models.CharField(max_length = 255)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, related_name = 'created_subtasks')   
    completed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, blank = True, related_name = 'completed_subtasks')
    created_at   = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null = True, blank = True)

    def __str__(self):
        return f"{self.title}  {self.ticket.ticket_number}"
    



class TicketActivity(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    ticket = models.ForeignKey(Ticket, on_delete = models.CASCADE, related_name = 'activities')
    performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, related_name = 'ticket_activities')


    ACTION_CHOICES = [

        ('created', 'Ticket Created'),
        ('status_changed', 'Status Changed'),
        ('priority_changed','Priority Changed'),
        ('assigned',  'Assigned'),
        ('commented','Commen ted'),
        ('attachment_added','Attachment Added'),
        ('subtask_added', 'Subtask Added'),
        ('subtask_completed','Subtask Completed'),
        ('updated', 'Ticket Updated'),
        ('due_date_changed','Due Date Changed'),
        
    ]

    action = models.CharField(max_length = 30, choices = ACTION_CHOICES)
    old_value = models.CharField(max_length = 255, blank = True, null = True)
    new_value = models.CharField(max_length = 255, blank = True, null = True)
    detail = models.TextField(blank = True, null = True)
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ['-created_at'] 



    def __str__(self):
        return f"{self.ticket.ticket_number}  {self.action} by {self.performed_by}"




class TicketComment(models.Model):        

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    ticket = models.ForeignKey(Ticket, on_delete = models.CASCADE, related_name = 'comments')    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True)
    comment    = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)
    is_edited = models.BooleanField(default = False)


    class Meta:
        ordering = ['created_at']  



    def __str__(self):
        return f"Comment by {self.user.email} on {self.ticket.ticket_number}"
    



class TicketHistory(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    ticket = models.ForeignKey(Ticket, on_delete = models.CASCADE, related_name = 'column_history')    
    moved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete =  models.SET_NULL, null = True)
    from_column = models.ForeignKey(BoardColumn, on_delete = models.SET_NULL, null = True, related_name = 'moved_from')
    to_column = models.ForeignKey(BoardColumn, on_delete = models.SET_NULL, null = True, related_name = 'moved_to')
    moved_at = models.DateTimeField(auto_now_add = True)
    
    
    def __str__(self):
        return f"{self.ticket.ticket_number}: {self.from_column}  {self.to_column}"
    
