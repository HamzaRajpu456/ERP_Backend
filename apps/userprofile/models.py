from django.db import models
from django.conf import settings
import uuid


class UserProfile(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    first_name = models.CharField(max_length = 20, blank = True)
    middle_name = models.CharField(max_length = 20, blank = True)
    last_name = models.CharField(max_length = 20, blank = True)
    father_name = models.CharField(max_length = 20, blank = True) 
    avatar_url = models.URLField(blank = True, null = True)

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = 'profile')
    
    dob = models.DateField(blank = True, null = True)
    cnic = models.CharField(max_length = 15, unique = True)
    cnic_front_url = models.URLField(blank = True, null = True)
    cnic_back_url = models.URLField(blank = True, null = True)


    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
    
    gender = models.CharField(max_length = 10, choices = GENDER_CHOICES, blank = True)
    nationality = models.CharField(max_length = 20, blank = True)
    religion    = models.CharField(max_length = 100, blank = True)

    MARITAL_STATUS_CHOICES = [

        ('single', 'Single'),
        ('married', 'Married'),
        ('divorced', 'Divorced'),
        ('widowed', 'Widowed'),

    ]

    marital_status = models.CharField(max_length = 15, choices = MARITAL_STATUS_CHOICES, blank = True)


    EMPLOYMENT_STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('terminated', 'Terminated'),
        ('resigned', 'Resigned'),
    ]

    employment_status = models.CharField(max_length = 10, choices = EMPLOYMENT_STATUS_CHOICES, default = 'active')


    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)


    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.user.email})"
    

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
    


class ContactDetail(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    phone = models.CharField(max_length = 50, blank = True)
    email = models.EmailField(max_length = 255, unique = True, blank = True, null = True)
    address = models.TextField(blank = True)
    province = models.CharField(max_length = 100, blank = True)
    city = models.CharField(max_length = 100, blank = True)
    district = models.CharField(max_length = 100, blank = True, null = True)

    profile = models.OneToOneField(UserProfile, on_delete = models.CASCADE, related_name = 'contact')

    emergency_contact_name = models.CharField(max_length = 50, blank = True, null = True)
    emergency_no = models.CharField(max_length = 50, blank = True, null = True)
    relation = models.CharField(max_length = 50, blank = True, null = True)

    

    def __str__(self):
        return f"Contact {self.profile.full_name}"
    



class EmployDetails(models.Model):

    id = models.UUIDField(primary_key = True, default=uuid.uuid4)
    employ_id = models.CharField(max_length = 50, blank = True, null = True, unique = True)
    department = models.CharField(max_length = 50, blank = True)
    designation = models.CharField(max_length = 50, blank = True)

    
    profile = models.OneToOneField(UserProfile, on_delete = models.CASCADE, related_name = 'employment')

    EMPLOYMENT_TYPE_CHOICES = [

        ('full_time', 'Full Time' ),
        ('part_time',  'Part Time'),
        ('contract',   'Contract'),
        ('internship', 'Internship'),

    ]

    employment_type = models.CharField(max_length = 20, choices = EMPLOYMENT_TYPE_CHOICES, blank = True)
    joining_date = models.DateField(blank = True, null = True)
    probation_end_date = models.DateField(blank = True, null = True)
    confirmation_date = models.DateField(blank = True, null = True)
    shift_start_time = models.TimeField(blank=True, null=True) 
    shift_end_time   = models.TimeField(blank=True, null=True) 


    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('terminated', 'Terminated'),
        ('resigned', 'Resigned'),
    ]

    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'active')
    supervisor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, blank = True, related_name = 'subordinates')


    JOB_TITLE_TYPE_CHOICES = [ 

        ('intern',    'Intern'),
        ('junior',    'Junior'),
        ('mid',       'Mid'),
        ('senior',    'Senior'),
        ('lead',      'Lead'),
        ('manager',   'Manager'),
        ('director',  'Director'),
    
    ]

    job_title_type = models.CharField(max_length = 20, choices = JOB_TITLE_TYPE_CHOICES, blank = True)


    WORK_LOCATION_CHOICES = [

        ('onsite',  'Onsite'),
        ('remote',  'Remote'),
        ('hybrid',  'Hybrid'),
    
    ]

    work_location = models.CharField(max_length = 20, choices = WORK_LOCATION_CHOICES, blank=True)
    


    def __str__(self):
        return f"Employment {self.profile.full_name}"
    



class SalaryBankDetail(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    bank_name = models.CharField(max_length = 100, blank = True)
    account_no = models.CharField(max_length = 100, blank = True)
    account_title = models.CharField(max_length = 100, blank = True)
    iban = models.CharField(max_length = 100, blank = True, null = True)

    profile = models.OneToOneField(UserProfile, on_delete = models.CASCADE, related_name = 'salary_bank')
    basic_salary = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    tax_deduction = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    provident_fund = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    advance_salary = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    other_deductions = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    total_deductions = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)
    net_salary = models.DecimalField(max_digits = 10, decimal_places = 2, null = True, blank = True)

    

    def __str__(self):
        return f"Salary {self.profile.full_name}"
    



class EducationalDetail(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    degree = models.CharField(max_length = 100)
    institution = models.CharField(max_length = 100)
    field_of_study = models.CharField(max_length = 100)


    ENROLL_STATUS_CHOICES = [

        ('completed', 'Completed'),
        ('awaited',   'Awaited'),
    
    ]

    enroll_status = models.CharField(max_length=20, choices = ENROLL_STATUS_CHOICES, default = 'completed')

    start_year = models.IntegerField(null = True, blank = True)
    end_year = models.IntegerField(null = True, blank = True)
    grade = models.DecimalField(max_digits = 5, decimal_places = 2, null = True, blank = True)
    
    profile = models.ForeignKey(UserProfile, on_delete = models.CASCADE, related_name = 'education')


    def __str__(self):
        return f"{self.degree}  {self.field_of_study}  {self.institution}"
    
    


class ExperienceDetail(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    profile = models.ForeignKey(UserProfile, on_delete = models.CASCADE, related_name = 'experience')
    company_name = models.CharField(max_length = 100)
    job_title    = models.CharField(max_length = 100)
    start_date   = models.DateField(null=True, blank=True)
    end_date     = models.DateField(null=True, blank=True)
    description  = models.TextField(blank=True)
    is_current = models.BooleanField(default = False)


    def __str__(self):
        return f"{self.job_title}   {self.company_name}"
    


class UserDocument(models.Model):

    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    profile = models.ForeignKey(UserProfile, on_delete = models.CASCADE, related_name = 'documents')

    DOCUMENT_TYPE_CHOICES = [

        ('cv',           'CV / Resume'),
        ('cnic',         'CNIC'),
        ('degree',       'Degree'),
        ('experience',   'Experience Letter'),
        ('other',        'Other'),

    ]

    document_type = models.CharField(max_length = 20, choices = DOCUMENT_TYPE_CHOICES)
    file_url   = models.URLField()
    file_name  = models.CharField(max_length = 100)
    uploaded_at = models.DateTimeField(auto_now_add = True)



    def __str__(self):
        return f"{self.document_type}   {self.profile.full_name}"
    