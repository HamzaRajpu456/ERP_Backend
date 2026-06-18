from rest_framework import serializers
from django.utils import timezone
from .models import  Board, BoardMember, BoardColumn, Ticket, TicketAttachment, SubTask, TicketActivity, TicketComment, TicketHistory



class BoardMemberSerializer(serializers.ModelSerializer):
 

    user_email = serializers.EmailField(source='user.email', read_only = True)
    user_id = serializers.UUIDField(source='user.id',    read_only = True)

    class Meta:

        model = BoardMember
        fields = [

            'id',
            'user_id',
            'user_email',
            'role',
            'joined_at',

        ]

        read_only_fields = ['id', 'joined_at', 'user_email', 'user_id']




class BoardColumnSerializer(serializers.ModelSerializer):
 

    tickets_count = serializers.SerializerMethodField()


    class Meta:

        model = BoardColumn
        fields = [

            'id',
            'name',
            'color',
            'status',
            'position',
            'tickets_count',
            'created_at',

        ]

        read_only_fields = ['id', 'created_at', 'tickets_count']


    def get_tickets_count(self, obj):
        return obj.tickets.count()
    



class BoardCreateSerializer(serializers.ModelSerializer):


    class Meta:

        model = Board
        fields = [

            'id',
            'name',
            'description',

        ]

        read_only_fields = ['id']



    def validate_name(self, value):
     
        if not value.strip():

            raise serializers.ValidationError('Board name should not be Empty!')
        
        return value
    


class BoardDetailSerializer(serializers.ModelSerializer):


    members = BoardMemberSerializer(source = 'board_members', many = True, read_only = True)
    columns = BoardColumnSerializer(many = True, read_only = True)

    created_by_email = serializers.EmailField(source = 'created_by.email', read_only = True)


    class Meta:

        model = Board
        fields = [

            'id',
            'name',
            'description',
            'created_by_email',
            'members',
            'columns',
            'created_at',
            
        ]
        read_only_fields = ['id', 'created_at']




class BoardListSerializer(serializers.ModelSerializer):
    

    created_by_email = serializers.EmailField(source = 'created_by.email', read_only = True)
    members_count = serializers.SerializerMethodField()


    class Meta:

        model = Board
        fields = [

            'id',
            'name',
            'description',
            'created_by_email',
            'members_count',
            'created_at',

        ]


    def get_members_count(self, obj):
        return obj.board_members.count()
    


class SubTaskSerializer(serializers.ModelSerializer):
  

    created_by_email = serializers.EmailField(source = 'created_by.email', read_only = True)

    class Meta:

        model = SubTask
        fields = [

            'id',
            'title',
            'created_by_email',
            'completed_at',
            'created_at',

        ]

        read_only_fields = ['id', 'created_by_email', 'completed_at', 'created_at']




class TicketAttachmentSerializer(serializers.ModelSerializer):
   

    uploaded_by_email = serializers.EmailField(source = 'uploaded_by.email', read_only = True)


    class Meta:

        model = TicketAttachment
        fields = [

            'id',
            'file_url',
            'file_name',
            'file_type',
            'uploaded_by_email',
            'uploaded_at',
       
        ]

        read_only_fields = ['id', 'uploaded_by_email', 'uploaded_at']




class TicketCommentSerializer(serializers.ModelSerializer):
    


    user_email = serializers.EmailField(source = 'user.email', read_only = True)


    class Meta:

        model = TicketComment
        fields = [

            'id',
            'user_email',
            'comment',
            'is_edited',
            'created_at',
            'updated_at'
        
        ]

        read_only_fields = [ 'id', 'user_email', 'is_edited', 'created_at', 'updated_at']


    def validate_comment(self, value):

        if not value.strip():

            raise serializers.ValidationError('Comment Cannot be Empty!')
        
        return value
    


class TicketActivitySerializer(serializers.ModelSerializer):
  

    performed_by_email = serializers.EmailField(source = 'performed_by.email', read_only = True)
    time_ago = serializers.SerializerMethodField()

    class Meta:

        model = TicketActivity
        fields = [

            'id',
            'performed_by_email',
            'action',
            'old_value',
            'new_value',
            'detail',
            'time_ago',
            'created_at',
       
        ]

        read_only_fields = fields



    def get_time_ago(self, obj):
       

        now = timezone.now()
        diff = now - obj.created_at

        seconds = diff.total_seconds()
        minutes = seconds // 60
        hours = minutes // 60
        days = diff.days


        if seconds < 60:
            return 'just now'
        elif minutes < 60:
            return f"{int(minutes)} minutes ago"
        elif hours < 24:
            return f"{int(hours)} hours ago"
        elif days < 7:
            return f"{days} days ago"
        else:
            return obj.created_at.strftime('%d %b %Y')
        



class TicketHistorySerializer(serializers.ModelSerializer):


    moved_by_email = serializers.EmailField(source = 'moved_by.email', read_only = True)
    from_column_name = serializers.CharField(source = 'from_column.name', read_only = True)
    to_column_name = serializers.CharField(source = 'to_column.name', read_only = True)


    class Meta:

        model  = TicketHistory
        fields = [

            'id',
            'moved_by_email',
            'from_column_name',
            'to_column_name',
            'moved_at',

        ]

        read_only_fields = fields



class TicketCreateSerializer(serializers.ModelSerializer):


    class Meta:

        model  = Ticket
        fields = [

            'id',
            'title',
            'description',
            'priority',
            'ticket_type',
            'assigned_to',
            'due_date',
            'status',

        ]

        read_only_fields = ['id']


    def validate_title(self, value):

        if not value.strip():

            raise serializers.ValidationError('Ticket titel is mondatory!')
        
        return value


class TicketUpdateSerializer(serializers.ModelSerializer):
  

    class Meta:

        model  = Ticket
        fields = [

            'id',
            'title',
            'description',
            'status',
            'priority',
            'ticket_type',
            'assigned_to',
            'due_date',
            'position',

        ]

        read_only_fields = ['id']



class TicketDetailSerializer(serializers.ModelSerializer):
 

    subtasks = SubTaskSerializer(many=True, read_only=True)
    attachments = TicketAttachmentSerializer(many=True, read_only=True)
    comments = TicketCommentSerializer(many=True, read_only=True)
    activities = TicketActivitySerializer(many=True, read_only=True)
    history = TicketHistorySerializer(
    source = 'column_history', many = True, read_only = True)



    assigned_to_email = serializers.EmailField(source = 'assigned_to.email', read_only = True)
    created_by_email  = serializers.EmailField(source = 'created_by.email', read_only = True)
    updated_by_email  = serializers.EmailField(source = 'updated_by.email', read_only = True )
    column_name = serializers.CharField(
    source = 'column.name', read_only = True )

    days_in_column = serializers.SerializerMethodField()


    class Meta:

        model  = Ticket
        fields = [

            'id',
            'ticket_number',
            'title',
            'description',
            'status',
            'priority',
            'ticket_type',
            'column_name',
            'days_in_column',
            'assigned_to',
            'assigned_to_email',
            'created_by_email',
            'updated_by_email',
            'due_date',
            'position',

            'subtasks',
            'attachments',
            'comments',
            'activities',
            'history',
            'created_at',
            'updated_at',

        ]

        read_only_fields = ['id', 'ticket_number', 'created_at', 'updated_at']



    def get_days_in_column(self, obj):
        

        last_move = obj.column_history.order_by('-moved_at').first()


        if last_move:

            diff = timezone.now() - last_move.moved_at
            return diff.days
        
        else:

            diff = timezone.now() - obj.created_at
            return diff.days




class TicketListSerializer(serializers.ModelSerializer):


    assigned_to_email = serializers.EmailField(source = 'assigned_to.email', read_only = True)
    column_name = serializers.CharField(source = 'column.name', read_only = True)
    days_in_column = serializers.SerializerMethodField()
    subtasks_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()


    class Meta:

        model  = Ticket
        fields = [

            'id',
            'ticket_number',
            'title',
            'status',
            'priority',
            'ticket_type',
            'column_name',
            'days_in_column',
            'assigned_to_email',
            'due_date',
            'subtasks_count',
            'comments_count',
            'position',
            'created_at',

        ]

    def get_days_in_column(self, obj):

        last_move = obj.column_history.order_by('-moved_at').first()

        if last_move:

            return (timezone.now() - last_move.moved_at).days
        
        return (timezone.now() - obj.created_at).days


    def get_subtasks_count(self, obj):
        return obj.subtasks.count()


    def get_comments_count(self, obj):
        return obj.comments.count()

