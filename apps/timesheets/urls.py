from django.urls import path
from .views import TimeSheetCreateView, TimeSheetStopView, TimeSheetDeleteView, TimeSheetUpdateView, AdminTimeSheetListView, MyTimeSheetListView, RunningTimerView, TimeSheetDetailView



urlpatterns = [

    path('start/', TimeSheetCreateView.as_view(), name = 'timesheet-start'),
    path('<uuid:timesheet_id>/stop/', TimeSheetStopView.as_view(), name = 'timesheet-stop'),

    path('<uuid:timesheet_id>/', TimeSheetDetailView.as_view(), name='timesheet-detail'),
    path('<uuid:timesheet_id>/update/', TimeSheetUpdateView.as_view(), name='timesheet-update'),
    path('<uuid:timesheet_id>/delete/', TimeSheetDeleteView.as_view(), name='timesheet-delete'),
 
    path('my-record/', MyTimeSheetListView.as_view(), name='my-timesheets'),
    path('running/', RunningTimerView.as_view(), name='running-timer'),
 
    path('admin/all/', AdminTimeSheetListView.as_view(), name='admin-timesheets'),
 
]