from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from apps.authentication.permissions import IsAdmin, IsManagerOrAdminUser
from .models import Board, BoardColumn, BoardMember, Ticket, TicketActivity, TicketAttachment, TicketComment, TicketHistory, SubTask

from .serializers import BoardCreateSerializer, BoardDetailSerializer, BoardListSerializer, BoardMemberSerializer, BoardColumnSerializer, TicketCreateSerializer, TicketDetailSerializer, TicketListSerializer, TicketUpdateSerializer, TicketHistorySerializer, TicketCommentSerializer, TicketAttachmentSerializer, TicketActivitySerializer, SubTaskSerializer

from apps.authentication.models import User

# Create your views here.

DEFAULT_COLUMNS = [

    ('TODO',                  'todo',                'gray'),
    ('In Progress',           'in_progress',          'blue'),
    ('Blocked',                'blocked',              'red'),
    ('Under Review',          'under_review',         'yellow'),
    ('Ready for QA',          'ready_for_qa',         'purple'),
    ('QA in Progress',        'qa_in_progress',       'orange'),
    ('Ready to Deploy',       'ready_to_deploy',      'teal'),
    ('Deploy to Production',  'deploy_to_production', 'pink'),
    ('Done',                  'done',                 'green'),

]


def create_default_columns(board):

    for index, (name, status_value, color) in enumerate(DEFAULT_COLUMNS):
        
        BoardColumn.objects.create(

            board = board,
            name = name,
            status = status_value,
            color = color,
            position = index,

        )


def log_activity(ticket, user, action, old_value = None, new_value = None, detail = None):

    TicketActivity.objects.create(

        ticket = ticket,
        performed_by = user,
        action = action, 
        old_value = old_value,
        new_value = new_value,
        detail = detail

    )        




class BoardCreateView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        serializer = BoardCreateSerializer(data = request.data)

        if serializer.is_valid():

            board = serializer.save(created_by = request.user)

            create_default_columns(board)

            BoardMember.objects.create(board = board, user = request.user, role = 'admin')

            return Response(BoardDetailSerializer(board).data, status = status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class BoardListView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.is_admin:

            boards = Board.objects.all().order_by('-created_at')

        else:

            boards = Board.objects.filter(membber = request.user).order_by('-last_activity_at')

        serializer = BoardListSerializer(boards, many = True)

        return Response(serializer.data, status = status.HTTP_200_OK)





class BoardDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, board_id):

        try:

            board = Board.objects.get(id  = board_id)

        except Board.DoesNotExist:

            return Response({'Error' : 'Board Not  FOund!'}, status = status.HTTP_404_NOT_FOUND)

        is_member = BoardMember.objects.filter(board = board, user = request.user).exists()

        if not is_member and not  request.user.is_admin:

            return Response({'Error': 'You are Not Member of This Board!'}, status = status.HTTP_403_FORBIDDEN)
            
        serializer = BoardDetailSerializer(board)

        return Response(serializer.data, status = status.HTTP_200_OK)
        




class BoardUpdateView(APIView):
 
    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, board_id):
    
        try:

            board = Board.objects.get(id = board_id)

        except Board.DoesNotExist:

            return Response({'Error': 'Board not Found!'}, status = status.HTTP_404_NOT_FOUND)

        serializer = BoardCreateSerializer(board, data = request.data, partial = True)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class BoardDeleteView(APIView):
   
    permission_classes = [IsAdmin]

    def delete(self, request, board_id):

        try:

            board = Board.objects.get(id = board_id)

        except Board.DoesNotExist:

            return Response({'Error': 'Board Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        board.delete()

        return Response({'Message': 'Board Deleted!'}, status = status.HTTP_200_OK)
    




class BoardMemberAddView(APIView):
   
    permission_classes = [IsManagerOrAdminUser]

    def post(self, request, board_id):

        try:

            board = Board.objects.get(id = board_id)

        except Board.DoesNotExist:
            
            return Response({'Error': 'Board Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        user_id = request.data.get('user_id')
        role = request.data.get('role', 'member')

        if BoardMember.objects.filter(board = board, user__id = user_id).exists():
            
            return Response({'Error': 'User already exists in member list !'}, status = status.HTTP_400_BAD_REQUEST)
        
        
        try:
            user = User.objects.get(id = user_id)

        except User.DoesNotExist:
            
            return Response({'Error': 'User Not Found!'}, status = status.HTTP_404_NOT_FOUND)
            
        memeber =  BoardMember.objects.create(board = board, user = user, role = role)

        return Response(BoardMemberSerializer(memeber).data, status = status.HTTP_201_CREATED)




class BoardMemberListView(APIView):
  
    permission_classes = [IsAuthenticated]

    def get(self, request, board_id):

        members = BoardMember.objects.filter(board__id = board_id)

        serializer = BoardMemberSerializer(members, many = True)

        return Response(serializer.data, status = status.HTTP_200_OK)






class BoardMemberRemoveView(APIView):
  
    permission_classes = [IsManagerOrAdminUser]

    def delete(self, request, board_id, member_id):

        try:

            member = BoardMember.objects.get(id = member_id, board__id = board_id)
        
        except BoardMember.DoesNotExist:
            
            return Response({'Error': 'Member Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        member.delete()
        
        return Response({'Message': 'Member Removed!'}, status = status.HTTP_200_OK)
    




class ColumnListView(APIView):
  
    permission_classes = [IsAuthenticated]


    def get(self, request, board_id):

        columns = BoardColumn.objects.filter(board__id = board_id).order_by('position')

        result = []

        for column in columns:

            tickets = column.tickets.all().order_by('position')

            result.append({

                'name':          column.name,
                'status':        column.status,
                'color':         column.color,
                'position':      column.position,
                'tickets_count': tickets.count(),

                'tickets':       TicketListSerializer(tickets, many = True).data}
                
            )


        return Response(result, status = status.HTTP_200_OK)
    





class TicketCreateView(APIView):
    
    permission_classes = [IsAuthenticated]


    def post(self, request, board_id):

        try:
        
            board = Board.objects.get(id = board_id)

        except Board.DoesNotExist:

            return Response({'Error': 'Board not found!'}, status = status.HTTP_404_NOT_FOUND)

        serializer = TicketCreateSerializer(data = request.data)

        if serializer.is_valid():

            ticket = serializer.save(board = board, created_by = request.user, updated_by = request.user)

 
            log_activity(
            
                ticket, request.user, 'created',
                detail = f"Ticket '{ticket.title}' created."
            )

            return Response(TicketDetailSerializer(ticket).data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)





class TicketDetailView(APIView):
  
    permission_classes = [IsAuthenticated]

    def get(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:

            return Response({'Error': 'Ticket Not Found'}, status = status.HTTP_404_NOT_FOUND)

        serializer = TicketDetailSerializer(ticket)

        return Response(serializer.data, status=status.HTTP_200_OK)


class TicketUpdateView(APIView):
 
    permission_classes = [IsAuthenticated]


    def put(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)
            
        except Ticket.DoesNotExist:

            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        old_priority = ticket.priority
        old_assigned = ticket.assigned_to

        serializer = TicketUpdateSerializer(ticket, data = request.data, partial = True)

        if serializer.is_valid():

            updated_ticket = serializer.save(updated_by = request.user)


            if 'priority' in request.data and old_priority != updated_ticket.priority:
               
                log_activity(

                    ticket, request.user, 'priority_changed',
                    old_value = old_priority, new_value = updated_ticket.priority

                )

            new_assigned = updated_ticket.assigned_to



            if 'assigned_to' in request.data and old_assigned != new_assigned:

                log_activity(
                
                    ticket, request.user, 'assigned',
                    old_value = str(old_assigned.email) if old_assigned else 'Unassigned',
                    new_value = str(new_assigned.email) if new_assigned else 'Unassigned'
                
                )

            return Response(TicketDetailSerializer(ticket).data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)    





class TicketStatusUpdateView(APIView):
  
    permission_classes = [IsAuthenticated]


    def put(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:

            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        new_status = request.data.get('status')
        

        valid_statuses = []

        for choice in Ticket.STATUS_CHOICES:
            valid_statuses.append(choice[0])


       
        if new_status not in valid_statuses:
            return Response({'Error': 'Invalid status.'}, status = status.HTTP_400_BAD_REQUEST)

        old_status = ticket.status
        old_column = ticket.column

        ticket.status     = new_status
        ticket.updated_by = request.user
        ticket.save()

        new_column = ticket.column

        if old_column != new_column:

            TicketHistory.objects.create(

                ticket = ticket, moved_by = request.user, 
                from_column = old_column, to_column = new_column
            )

        log_activity(ticket, request.user, 'status_changed', old_value = old_status, new_value = new_status)


        return Response(TicketDetailSerializer(ticket).data, status = status.HTTP_200_OK)





class TicketDeleteView(APIView):

    permission_classes = [IsAdmin]


    def delete(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:

            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        ticket.delete()

        return Response({'Message': 'Ticket Deleted'}, status = status.HTTP_200_OK)





class SubTaskCreateView(APIView):
   

    permission_classes = [IsAuthenticated]


    def post(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:

            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        serializer = SubTaskSerializer(data = request.data)

        if serializer.is_valid():

            subtask = serializer.save(ticket = ticket, created_by = request.user)

            log_activity(

                ticket, request.user, 'subtask_added',
                new_value = subtask.title
            
            )

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)





class SubTaskToggleView(APIView):
 

    permission_classes = [IsAuthenticated]


    def put(self, request, subtask_id):

        try:

            subtask = SubTask.objects.get(id = subtask_id)

        except SubTask.DoesNotExist:

            return Response({'Error': 'Subtask Not Found!'}, status = status.HTTP_404_NOT_FOUND)


        if subtask.completed_at:

            subtask.completed_at = None
            subtask.completed_by =None

        else:

            subtask.completed_by = request.user
            subtask.completed_at = timezone.now()

        subtask.save()


        if subtask.completed_at:

            log_activity(

                subtask.ticket, request.user, 'subtask_completed',
                new_value = subtask.title)

        return Response(SubTaskSerializer(subtask).data, status = status.HTTP_200_OK)






class SubTaskDeleteView(APIView):
  

    permission_classes = [IsAdmin]


    def delete(self, request, subtask_id):

        try:

            subtask = SubTask.objects.get(id = subtask_id)

        except SubTask.DoesNotExist:
            
            return Response({'Error': 'Subtask Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        subtask.delete()

        return Response({'Message': 'Subtask Deleted!'},  status = status.HTTP_200_OK)






class AttachmentCreateView(APIView):
  
    permission_classes = [IsAuthenticated]


    def post(self, request, ticket_id):

        try:

            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:
         
            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        serializer = TicketAttachmentSerializer(data = request.data)


        if serializer.is_valid():

            attachment = serializer.save(ticket = ticket, uploaded_by = request.user)

            log_activity(

                ticket, request.user, 'attachment_added',
                new_value = attachment.file_name

            )

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)




class AttachmentDeleteView(APIView):
  
    permission_classes = [IsAuthenticated]


    def delete(self, request, attachment_id):

        try:

            attachment = TicketAttachment.objects.get(id = attachment_id)

        except TicketAttachment.DoesNotExist:
            
            return Response({'Error': 'Attachment Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        attachment.delete()

        return Response({'Message': 'Attachment Deleted Successfully!'}, status = status.HTTP_200_OK)





class CommentCreateView(APIView):

    permission_classes = [IsAuthenticated]


    def post(self, request, ticket_id):
        try:
            ticket = Ticket.objects.get(id = ticket_id)

        except Ticket.DoesNotExist:
            
            return Response({'Error': 'Ticket Not Found!'}, status = status.HTTP_404_NOT_FOUND)


        serializer = TicketCommentSerializer(data = request.data)

        if serializer.is_valid():

            comment = serializer.save(ticket = ticket, user = request.user)

            log_activity(

                ticket, request.user, 'commented',
                detail=comment.comment[:100]
                
            )

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)



class CommentDeleteView(APIView):
    
    permission_classes = [IsAuthenticated]


    def delete(self, request, comment_id):

        try:

            comment = TicketComment.objects.get(id = comment_id, user = request.user)
        
        except TicketComment.DoesNotExist:
        
            return Response({'Error': 'Comment Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        comment.delete()

        return Response({'Message': 'Comment Deleted!'}, status = status.HTTP_200_OK)