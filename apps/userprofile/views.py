from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import UserProfile, UserDocument, EmployDetails, SalaryBankDetail, EducationalDetail, ExperienceDetail, ContactDetail
from .serializers import UserProfileSerializer, UserProfileListSerializer, ContactDetailSerializer, EmploymentDetailSerializer, SalaryBankDetailSerializer, EducationalDetailSerializer, ExperienceDetailSerializer, UserDocumentSerializer

from apps.authentication.permissions import IsManagerOrAdminUser




def get_profile(user):

    try:
        return UserProfile.objects.get(user = user)
    
    except UserProfile.DoesNotExist:
        return None
    




class MyProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        profile = get_profile(request.user)

        if not profile:
            return  Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)
        


        serializer = UserProfileSerializer(profile)
        return Response(serializer.data, status = status.HTTP_200_OK)
    




class CreateProfileView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        if UserProfile.objects.filter(user = request.user).exists():
            return Response({'Error': 'Profile Is Already Exist!'}, status = status.HTTP_400_BAD_REQUEST)


        serializer = UserProfileSerializer(data = request.data)


        if serializer.is_valid():

            serializer.save(user = request.user)
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class UserProfileListView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def get(self, request):

        profiles = UserProfile.objects.all()

        serializer = UserProfileListSerializer(profiles, many = True)
        return Response(serializer.data)
    




class UserProfileDetailView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def get(self, request, profile_id):
        
        try:
           profile = UserProfile.objects.get(id = profile_id)
        
        except UserProfile.DoesNotExist:
            return Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)


        serializer = UserProfileSerializer(profile)
        return Response (serializer.data)
    




class UpdateProfileView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)
        
        except UserProfile.DoesNotExist:
            return Response({'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)

        
        serializer = UserProfileListSerializer(profile, data = request.data, partial = True)
        
        if serializer.is_valid():
            serializer.save()
            
            return Response(serializer.data)
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class CreatContacteView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        profile = get_profile(request.user)

        if not profile:
            return Response({'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)
        

        if ContactDetail.objects.filter(profile = profile).exists():
            return Response({'Error': 'Contact Detail is Already Exist'}, status = status.HTTP_400_BAD_REQUEST)
        

        serializer = ContactDetailSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save(profile = profile)
            return Response(serializer.data, status = status.HTTP_200_OK)
        

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)





class ContactDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:
            return Response({'Error': 'Profile Nor Found!'})


        
        try:
            contact = ContactDetail.objects.get(profile = profile)

        except ContactDetail.DoesNotExist:
            return Response({'Error': 'Contact Detail Not Found!'}, status = status.HTTP_404_NOT_FOUND)
        
        serializer = ContactDetailSerializer(contact)
        
        return Response(serializer.data)
    


    


class UpdateContactView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, profile_id):


        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:

            return Response({'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)
        
        try:
            contact = ContactDetail.objects.get(profile = profile)

        except ContactDetail.DoesNotExist:
            return Response({'Error': 'Contact Detail Not Found'}, status = status.HTTP_404_NOT_FOUND)


        serializer = ContactDetailSerializer(contact, data = request.data, partial = True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status = status.HTTP_400)





class EmployDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:
            return Response({'Error': 'Profile Nor Found!'}, status = status.HTTP_404_NOT_FOUND)
        

        try:
            employment = EmployDetails.objects.get(profile = profile)

        except EmployDetails.DoesNotExist:
            return Response({'Error': 'Details Not Found'}, status = status.HTTP_404_NOT_FOUND)


        serializer = EmploymentDetailSerializer(employment)
        return Response(serializer.data)





class CreateEmployView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def post(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:
            return Response({'Error': 'Profile Not Found!'})


        if EmployDetails.objects.filter(profile = profile).exists():

            return Response({'Employment Detail is Already Exist'}, status = status.HTTP_400_BAD_REQUEST)


        serializer = EmploymentDetailSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(profile = profile)
        
            return Response(serializer.data)
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class UpdateEmployView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:
            return Response({'Error': 'profile Does Not Exist'}, status = status.HTTP_404_NOT_FOUND)
        
        
        try:
            employment = EmployDetails.objects.get(profile = profile)

        except EmployDetails.DoesNotExist:

            return Response({'Error': 'Details Not Found!'}, status = status.HTTP_404_NOT_FOUND)   
 
        serializer = EmploymentDetailSerializer(employment, data = request.data, partial = True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status = status.HTTP_200_OK)
        

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    



class CreateSalaryView(APIView):
    
    permission_classes = [IsManagerOrAdminUser]

    def post(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:

            return Response({'Error': 'Profile Not Found.'}, status = status.HTTP_404_NOT_FOUND)

        if SalaryBankDetail.objects.filter(profile = profile).exists():

            return Response(
                {'Error': 'Detail Already Exist'}, status = status.HTTP_400_BAD_REQUEST)


        serializer = SalaryBankDetailSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save(profile = profile)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)




class SalaryDetailView(APIView):
    

    permission_classes = [IsManagerOrAdminUser]

    def get(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:

            return Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        try:
            salary = SalaryBankDetail.objects.get(profile = profile)

        except SalaryBankDetail.DoesNotExist:

            return Response(
                {'Error': 'Details Not Found.'}, status = status.HTTP_404_NOT_FOUND)

        serializer = SalaryBankDetailSerializer(salary)

        return Response(serializer.data, status = status.HTTP_200_OK) 


    
        



class UpdateSalaryView(APIView):
   
    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, profile_id):

        try:
            profile = UserProfile.objects.get(id = profile_id)

        except UserProfile.DoesNotExist:

            return Response({'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)


        try:
            salary = SalaryBankDetail.objects.get(profile = profile)

        except SalaryBankDetail.DoesNotExist:

            return Response({'Error': 'Detail Not Found'}, status = status.HTTP_404_NOT_FOUND)

        serializer = SalaryBankDetailSerializer(salary, data = request.data, partial = True)
        
        
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    




class CreateEducationView(APIView):
    
    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        profile = get_profile(request.user)

        if not profile:

            return Response(
                {'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)

        serializer = EducationalDetailSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save(profile = profile)

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    





class EducationDetailView(APIView):
   
    permission_classes = [IsAuthenticated]

    def get(self, request, education_id):

        try:
            education = EducationalDetail.objects.get(id = education_id)

        except EducationalDetail.DoesNotExist:
            return Response ({'Error': 'Record Not Found!'}, status = status.HTTP_404_NOT_FOUND)
            

        serializer = EducationalDetailSerializer(education)

        return Response(serializer.data, status = status.HTTP_200_OK)




    

class UpdateEducationView(APIView):
   
    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, education_id):

        try:
            education = EducationalDetail.objects.get(id = education_id)

        except EducationalDetail.DoesNotExist:

            return Response({'Error': 'Education Record Not Found!'}, status = status.HTTP_404_NOT_FOUND)


        serializer = EducationalDetailSerializer(education, data = request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status = status.HTTP_200_OK)
        

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    





class ExperienceCreateView(APIView):

    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        profile = get_profile(request.user)

        if not profile:

            return Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        serializer = ExperienceDetailSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save( profile = profile)

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    






class ExperienceDetialView(APIView):
   
    permission_classes = [IsAuthenticated]

    def get(self, request, experience_id):

        try:
            experience = ExperienceDetail.objects.get(id = experience_id)
    
        except ExperienceDetail.DoesNotExist:
            return Response({'Error': 'Experience Record Not Found!'}, status = status.HTTP_404_NOT_FOUND)
        

        serializer = ExperienceDetailSerializer(experience)

        return Response(serializer.data, status = status.HTTP_200_OK)
    

    





class UpdateExperienceView(APIView):
    
    permission_classes = [IsManagerOrAdminUser]

    def put(self, request, experience_id):

        try:

            experience = ExperienceDetail.objects.get(id = experience_id)

        except ExperienceDetail.DoesNotExist:

            return Response({'Error': 'Experience Record Not Found!'}, status = status.HTTP_404_NOT_FOUND)


        serializer = ExperienceDetailSerializer(experience, data = request.data, partial = True)


        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status = status.HTTP_200_OK)
        

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    





class CreateDocumentView(APIView):
    
    permission_classes = [IsManagerOrAdminUser]

    def post(self, request):

        profile = get_profile(request.user)

        if not profile:

            return Response({'Error': 'Profile Not Found'}, status = status.HTTP_404_NOT_FOUND)


        serializer = UserDocumentSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(profile = profile)

            return Response(serializer.data, status = status.HTTP_201_CREATED)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)






class DocumentListView(APIView):
   
    permission_classes = [IsManagerOrAdminUser]

    def get(self, request):

        profile = get_profile(request.user)

        if not profile:

            return Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)

        documents = UserDocument.objects.filter(profile = profile)
        serializer = UserDocumentSerializer(documents, many = True)

        return Response(serializer.data, status = status.HTTP_200_OK)
    




    


