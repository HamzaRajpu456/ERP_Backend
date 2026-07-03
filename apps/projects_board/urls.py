from django.urls import path
from .views import (  

    BoardCreateView, BoardListView, BoardDetailView, BoardUpdateView, BoardDeleteView,
    BoardMemberAddView, BoardMemberListView, BoardMemberRemoveView,
    TicketCreateView, TicketDetailView, TicketUpdateView, TicketStatusUpdateView, TicketDeleteView, 
    SubTaskCreateView, SubTaskToggleView, SubTaskDeleteView,
    AttachmentCreateView, AttachmentDeleteView,
    CommentCreateView, CommentDeleteView, 
    ColumnListView,

)


urlpatterns = [

    path('boards/create/', BoardCreateView.as_view(), name='board-create'),
    path('boards/', BoardListView.as_view(), name='board-list'),
    path('boards/<uuid:board_id>/', BoardDetailView.as_view(), name='board-detail'),
    path('boards/<uuid:board_id>/update/', BoardUpdateView.as_view(), name='board-update'),
    path('boards/<uuid:board_id>/delete/', BoardDeleteView.as_view(),name='board-delete'),


    path('boards/<uuid:board_id>/members/add/', BoardMemberAddView.as_view(), name='member-add'),
    path('boards/<uuid:board_id>/members/', BoardMemberListView.as_view(), name='member-list'),
    path('boards/<uuid:board_id>/members/<uuid:member_id>/delete/', BoardMemberRemoveView.as_view(), name='member-delete'),


    path('boards/<uuid:board_id>/columns/', ColumnListView.as_view(), name='column-list'),


    path('boards/<uuid:board_id>/tickets/create/', TicketCreateView.as_view(), name='ticket-create'),
    path('tickets/<uuid:ticket_id>/', TicketDetailView.as_view(), name='ticket-detail'),
    path('tickets/<uuid:ticket_id>/update/', TicketUpdateView.as_view(), name='ticket-update'),
    path('tickets/<uuid:ticket_id>/status/', TicketStatusUpdateView.as_view(), name='ticket-status'),
    path('tickets/<uuid:ticket_id>/delete/', TicketDeleteView.as_view(), name='ticket-delete'),
 

    path('tickets/<uuid:ticket_id>/attachments/create/', AttachmentCreateView.as_view(), name='attachment-create'),
    path('attachments/<uuid:attachment_id>/delete/', AttachmentDeleteView.as_view(), name='attachment-delete'),


    path('tickets/<uuid:ticket_id>/subtasks/create/', SubTaskCreateView.as_view(), name='subtask-create'),
    path('subtasks/<uuid:subtask_id>/toggle/', SubTaskToggleView.as_view(), name='subtask-toggle'),
    path('subtasks/<uuid:subtask_id>/delete/', SubTaskDeleteView.as_view(), name='subtask-delete'),


    path('tickets/<uuid:ticket_id>/comments/create/', CommentCreateView.as_view(), name='comment-create'),
    path('comments/<uuid:comment_id>/delete/', CommentDeleteView.as_view(), name='comment-delete'),
    


]