from django.urls import path
from .views import (

    MyProfileView, CreateProfileView, UserProfileListView, UserProfileDetailView , UpdateProfileView,
    CreatContacteView, ContactDetailView, UpdateContactView,
    CreateEmployView, EmployDetailView, UpdateEmployView,
    CreateSalaryView, SalaryDetailView, UpdateSalaryView, 
    CreateEducationView, EducationDetailView, UpdateEducationView,
    ExperienceCreateView, ExperienceDetialView, UpdateExperienceView,
    CreateDocumentView, DocumentListView

)



urlpatterns = [
    
    path('my-profile/', MyProfileView.as_view(), name='my-profile'),
    path('create/', CreateProfileView.as_view(), name='create-profile'),
    path('list/', UserProfileListView.as_view(), name='profile-list'),
    path('<uuid:profile_id>/', UserProfileDetailView.as_view(), name='profile-detail'),
    path('<uuid:profile_id>/update/', UpdateProfileView.as_view(), name='update-profile'),

    path('contact/create/', CreatContacteView.as_view(), name='create-contact'),
    path('contact/<uuid:profile_id>/', ContactDetailView.as_view(), name='contact-detail'),
    path('contact/<uuid:profile_id>/update/', UpdateContactView.as_view(), name='update-contact'),  

    path('employ/<profile_id>/create/', CreateEmployView.as_view(), name='create-employ'),
    path('employ/<uuid:profile_id>/', EmployDetailView.as_view(), name='employ-detail'),
    path('employ/<uuid:profile_id>/update/', UpdateEmployView.as_view(), name='update-employ'),

    path('salary/<uuid:profile_id>/create/', CreateSalaryView.as_view(), name='create-salary'),
    path('salary/<uuid:profile_id>/', SalaryDetailView.as_view(), name='salary-detail'),
    path('salary/<uuid:profile_id>/update/', UpdateSalaryView.as_view(), name='update-salary'),
 
    path('education/create/', CreateEducationView.as_view(), name='create-education'),
    path('education/<uuid:education_id>/', EducationDetailView.as_view(), name='education-detail'),
    path('education/<uuid:education_id>/update/', UpdateEducationView.as_view(), name='update-education'),

    path('experience/create/', ExperienceCreateView.as_view(), name='create-experience'),
    path('experience/<uuid:experience_id>/', ExperienceDetialView.as_view(), name='experience-detail'),
    path('experience/<uuid:experience_id>/update/', UpdateExperienceView.as_view(), name='update-experience'),

    path('documents/create/', CreateDocumentView.as_view(), name='create-document'),
    path('documents/', DocumentListView.as_view(), name='document-list'),


]