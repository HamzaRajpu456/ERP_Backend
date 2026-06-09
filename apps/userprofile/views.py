from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import UserProfile, UserDocument, EmploymentDetails, SalaryBankDetail, EducationalDetail, ExperienceDetail
from .serializers import UserProfileSerializer, UserProfileListSerializer, ContactDetailSerializer, EmploymentDetailSerializer, SalaryBankDetailSerializer, EducationalDetailSerializer, ExperienceDetailSerializer, UserDocumentSerializer

from apps.authentication.permissions import IsAdmin, IsManagerOrAdminUser




def get_profile(user):

    try:
        return UserProfile.objects.get(user = user)
    
    except UserProfile.DoesNotExist:
        return None
    




class MyProfileView(APIView):

    def get(self, request):

        profile = get_profile(request.user)

        if not profile:
            return  Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)
        


        serializer = UserProfileSerializer(profile)
        return Response(serializer.data, status = status.HTTP_200_OK)
    




class CreateProfileView(APIView):

    permission_classes = [IsAuthenticated]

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

    permission_classes = [IsAuthenticated]

    def put(self, request):

        profile = get_profile(request.user)


        if not profile:
            return Response({'Error': 'Profile Not Found!'}, status = status.HTTP_404_NOT_FOUND)
        
        serializer = UserProfileSerializer(profile, data = request.data, partial = True)

        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        
        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST)
    

