from rest_framework import serializers
from .models import (
    UserProfile,
    ContactDetail,
    EmployDetails,
    SalaryBankDetail,
    EducationalDetail,
    ExperienceDetail,
    UserDocument,
)




class ContactDetailSerializer(serializers.ModelSerializer):

    class Meta:

        model = ContactDetail
        fields = [

            'id',
            'phone',
            'email',
            'address',
            'province',
            'city',
            'district',
            'emergency_contact_name',
            'emergency_no',
            'relation',

        ]


class EmploymentDetailSerializer(serializers.ModelSerializer):

    supervisor_email = serializers.EmailField(source = 'supervisor.email', read_only = True)
 
    class Meta:

        model = EmployDetails
        fields = [

           'id',
            'employ_id',
            'department',
            'designation',
            'employment_type',
            'joining_date',
            'probation_end_date',
            'confirmation_date',
            'shift_start_time',
            'shift_end_time',
            'status',
            'supervisor',        
            'supervisor_email',  
            'job_title_type',
            'work_location',

        ]

        read_only_fields = ['id', 'supervisor_email']




class SalaryBankDetailSerializer(serializers.ModelSerializer):

    class Meta:

        model = SalaryBankDetail
        fields = [
            
            'id',
            'bank_name',
            'account_no',
            'account_title',
            'iban',
            'basic_salary',
            'tax_deduction',
            'provident_fund',
            'advance_salary',
            'other_deductions',
            'total_deductions',
            'net_salary',

        ]

        read_only_fields = ['id']

        




class EducationalDetailSerializer(serializers.ModelSerializer):

    class Meta:

        model = EducationalDetail
        fields = [

            'id',
            'degree',
            'institution',
            'field_of_study',
            'enroll_status'
            'start_year',
            'end_year',
            'grade',

        ]
        read_only_fields = ['id']




class ExperienceDetailSerializer(serializers.ModelSerializer):

    class Meta:

        model = ExperienceDetail
        fields = [

            'id',
            'company_name',
            'job_title',
            'start_date',
            'end_date',
            'description',
            'is_current',

        ]

        read_only_fields = ['id']
        

    def validate(self, data):

        is_current = data.get('is_current', False)
        end_date = data.get('end_date', None)

        if not is_current and not end_date:
            raise serializers.ValidationError('End date is mandatory if you are not working!')
        
        return data
    



class UserDocumentSerializer(serializers.ModelSerializer):

    class Meta:

        model = UserDocument
        fields = [

            'id',
            'document_type',
            'file_url',
            'file_name',
            'uploaded_at',

        ]

        read_only_fields = ['id', 'uploaded_at']




    
class UserProfileSerializer(serializers.ModelSerializer):
    
    
    contact    = ContactDetailSerializer(read_only=True)
    employment = EmploymentDetailSerializer(read_only=True)
    salary_bank = SalaryBankDetailSerializer(read_only=True)
    education  = EducationalDetailSerializer(many=True, read_only=True)
    experience = ExperienceDetailSerializer(many=True, read_only=True)
    documents  = UserDocumentSerializer(many=True, read_only=True)

    
    email = serializers.EmailField(source='user.email', read_only=True)
    role  = serializers.CharField(source='user.role',  read_only=True)

    
    class Meta:

        model = UserProfile
        fields = [

            'id',
            'email',        
            'role',        
            'first_name',
            'middle_name',
            'last_name',
            'father_name',
            'avatar_url',
            'dob',
            'cnic',
            'cnic_front_url',
            'cnic_back_url',
            'gender',
            'nationality',
            'religion',
            'marital_status',
            'joining_date',
            'employment_status',
            'created_at',
            'updated_at',

            'contact',
            'employment',
            'salary_bank',
            'education',
            'experience',
            'documents',

        ]


        read_only_fields = [
            'id',
            'email',
            'role',
            'created_at',
            'updated_at',

        ]
        




class UserProfileListSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(source='user.email', read_only=True)
    role  = serializers.CharField(source='user.role',  read_only=True)

    class Meta :

        model = UserProfile
        fields = [

            'id',
            'email',
            'role',
            'first_name',
            'last_name',
            'avatar_url',
            'employment_status',

        ]