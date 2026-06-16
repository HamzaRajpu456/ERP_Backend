from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.db.models import Sum
from collections import defaultdict

from apps.authentication.permissions import IsAdmin, IsManagerOrAdminUser
from .models import TimeSheet
from .serializers import TimeSheetCreateSerializer, TimeSheetStopSerializer, TimeSheetDailySummarySerializer, TimeSheetDetailSerializer, TimeSheetListSerializer, TimeSheetUpdateSerializer

# Create your views here.


class TimeSheetCreateView(APIView):
 
    permission_classes = [IsAuthenticated]

    def post(self, request):

        running = TimeSheet.objects.filter(user = request.user, is_running = True).first()

        if running:
            return Response({'Error': 'Timer is Already Running!', 'running_entry': TimeSheetDetailSerializer(running).data}, status = status.HTTP_400_BAD_REQUEST)


        serializer = TimeSheetCreateSerializer(data = request.data)
 

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    

class TimeSheetStopView(APIView):
    
    permission_classes = [IsAuthenticated]

    def put(self, request, timesheet_id):

        try:

            timesheet = TimeSheet.objects.get(id = timesheet_id, user = request.user)
        
        except TimeSheet.DoesNotExist:

            return Response({'Error': 'Timesheet Not Found.'}, status = status.HTTP_404_NOT_FOUND)

        if not timesheet.is_running: 
            
            return Response({'Error': 'Timer Already Stop!'}, status = status.HTTP_400_BAD_REQUEST)

        serializer = TimeSheetStopSerializer(timesheet, data = request.data, partial = True)

        if serializer.is_valid():
            print(request.data)
            print(serializer.validated_data)

            serializer.save()

            return Response(TimeSheetDetailSerializer(timesheet).data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class TimeSheetUpdateView(APIView):
    
    permission_classes = [IsAuthenticated]

    def put(self, request, timesheet_id):

        try:

            timesheet = TimeSheet.objects.get(id = timesheet_id, user = request.user)
        
        except TimeSheet.DoesNotExist:

            return Response({'Error': 'TimeSheet Not  Found'}, status = status.HTTP_404_NOT_FOUND)

        serializer = TimeSheetUpdateSerializer(timesheet, data = request.data, partial = True)

        if serializer.is_valid():

            serializer.save()

            return Response(TimeSheetDetailSerializer(timesheet).data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)



class TimeSheetDeleteView(APIView):
  
    permission_classes = [IsAuthenticated]

    def delete(self, request, timesheet_id):
        try:

            timesheet = TimeSheet.objects.get(id = timesheet_id, user = request.user)
        
        except TimeSheet.DoesNotExist:
            
            return Response({'Error': 'Timesheet Not Found'}, status = status.HTTP_404_NOT_FOUND)

        timesheet.delete()

        return Response({'Message': 'Timesheet deleted!'}, status = status.HTTP_200_OK)




class TimeSheetDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, timesheet_id):
        try:
            timesheet = TimeSheet.objects.get(id = timesheet_id, user = request.user)
       
        except TimeSheet.DoesNotExist:
            
            return Response({'Error': 'Timesheet NOt Found.'}, status = status.HTTP_404_NOT_FOUND)

        serializer = TimeSheetDetailSerializer(timesheet)
        
        return Response(serializer.data, status = status.HTTP_200_OK)
    



class MyTimeSheetListView(APIView):


    permission_classes = [IsAuthenticated]

    def get(self, request):

        timesheets = TimeSheet.objects.filter(user = request.user).order_by('-work_date', '-start_time')


        grouped = defaultdict(list)

        for entry in timesheets:

            grouped[entry.work_date].append(entry)

        result = []

        for date, entries in grouped.items():

            total_minutes = sum(e.totel_duration for e in entries 
            
            if e.totel_duration)

            hours   = total_minutes // 60
            minutes = total_minutes % 60

            result.append({
                'work_date':     date,
                'total_minutes': total_minutes,
                'total_display': f"{hours:02d}:{minutes:02d}",
                'entries': TimeSheetListSerializer(entries, many = True).data})

        return Response(result, status = status.HTTP_200_OK)



class RunningTimerView(APIView):

    
    permission_classes = [IsAuthenticated]

    def get(self, request):

        try:
            
            timesheet = TimeSheet.objects.get(user = request.user, is_running = True)
            
            serializer = TimeSheetDetailSerializer(timesheet)
            
            return Response({'is_running': True, 'entry': serializer.data}, status = status.HTTP_200_OK)
        
        except TimeSheet.DoesNotExist:

            return Response({'is_running': False}, status = status.HTTP_200_OK)
        


class AdminTimeSheetListView(APIView):
   
    permission_classes = [IsManagerOrAdminUser]

    def get(self, request):

        timesheets = TimeSheet.objects.all().order_by('-work_date', '-start_time')

        user_id = request.query_params.get('user_id')

        if user_id:

            timesheets = timesheets.filter(user__id = user_id)

        date = request.query_params.get('date')

        if date:

            timesheets = timesheets.filter(work_date = date)

        serializer = TimeSheetDetailSerializer(timesheets, many = True)

        return Response(serializer.data, status = status.HTTP_200_OK)
    
