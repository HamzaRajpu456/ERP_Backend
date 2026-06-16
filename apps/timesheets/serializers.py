from rest_framework import serializers
from .models import TimeSheet
from django.utils import timezone


class TimeSheetCreateSerializer(serializers.ModelSerializer):

    class Meta:

        model = TimeSheet
        fields = [

            'id',
            'project_name',
            'description',
            'start_time',
            'work_date',
        ]

        read_only_fields = ['id']

    
    def validate_start_time(self, value):

        if value > timezone.now():

            raise serializers.ValidationError('Start Time Can not be in Future Date!')
        
        return value
    


    def create(self, validate_data):

        if 'work_date' not in validate_data:

            validate_data['work_date'] = validate_data['start_time'].date()

        validate_data['is_running'] = True

        return super().create(validate_data)




class TimeSheetStopSerializer(serializers.ModelSerializer):

    class Meta:

        model = TimeSheet
        fields = [

            'id',
            'end_time',
            'totel_duration',
            'is_running',

        ]

        read_only_fields = ['id', 'totel_duration', 'is_running']


    def validate_end_time(self, value):

        if self.instance and value < self.instance.start_time:

            raise  serializers.ValidationError('End time cannot be before start time')
        
        return value
    

    def update(self, instance, validated_data):

        

        instance.end_time = validated_data['end_time']
        instance.is_running = False
        instance.save()
        return instance
    


class TimeSheetUpdateSerializer(serializers.ModelSerializer):

    class Meta:

        model = TimeSheet
        fields = [

            'id',
            'project_name',
            'description',
            'start_time',
            'end_time',

        ]    

        read_only_fields = ['id']


    
    def validate(self, data):

        start = data.get('start_time', self.instance.start_time)
        end = data.get('end_time', self.instance.end_time)


        if end and start and end < start:

            raise serializers.ValidationError('End time can not be before start Time')
        
        return data
    


class TimeSheetDetailSerializer(serializers.ModelSerializer):

    duration_display = serializers.SerializerMethodField()

    class Meta:

        model  = TimeSheet
        fields = [

            'id',
            'project_name',
            'description',
            'start_time',
            'end_time',
            'totel_duration',
            'duration_display',  
            'is_running',
            'work_date',
            'created_at',
            'updated_at',

        ]

        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_duration_display(self, obj):
    
        if not obj.totel_duration:
            return '0h 0min'

        hours   = obj.totel_duration // 60   
        minutes = obj.totel_duration % 60  

        return f"{hours}h {minutes}min"
            



class TimeSheetListSerializer(serializers.ModelSerializer):
    

    duration_display = serializers.SerializerMethodField()

    class Meta:

        model  = TimeSheet
        fields = [

            'id',
            'project_name',
            'description',
            'start_time',
            'end_time',
            'duration_display',
            'is_running',
            'work_date',

        ]

    def get_duration_display(self, obj):

        if not obj.totel_duration:
            return '0h 0min'
        
        hours   = obj.totel_duration // 60
        minutes = obj.totel_duration % 60

        return f"{hours}h {minutes}min"





class TimeSheetDailySummarySerializer(serializers.Serializer):


    work_date        = serializers.DateField()
    total_minutes    = serializers.IntegerField()
    total_display    = serializers.SerializerMethodField()
    entries          = TimeSheetListSerializer(many=True)


    def get_total_display(self, obj):
        

        minutes = obj.get('total_minutes', 0)
        hours   = minutes // 60
        mins    = minutes % 60

        return f"{hours:02d}:{mins:02d}"