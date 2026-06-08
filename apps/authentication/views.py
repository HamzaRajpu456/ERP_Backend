from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from .serializers import InviteUserSerializer, AcceptInviteSerializer, LoginSerializer, UserDetailSerializer, UserListSerializer

from .models import User
from django.contrib.auth import authenticate
from .permissions import IsAdmin

# Create your views here.


def get_tokens_for_user(user):

    refresh = RefreshToken.for_user(user)

    return {

        'refresh': str(refresh),
        'access': str(refresh.access_token),

    }


class InviteUserView(APIView):

    permission_classes = [IsAdmin]


    def post(self, request):

        serializer = InviteUserSerializer(data = request.data)

        if serializer.is_valid():

            user = serializer.save()

            return Response({'Message': f'Inviation Sent to {user.email} Successfully!', 'user': UserDetailSerializer(user).data})
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    



class AcceptInviteView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = AcceptInviteSerializer(data = request.data)

        if serializer.is_valid():

            user = serializer.save()
            tokens = get_tokens_for_user(user)

            return Response({'Message': 'Invitation Accepted Successfully!', 'Tokens': tokens, 'user': UserDetailSerializer(user).data})

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
        


class LoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = LoginSerializer(data = request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']
            password = serializer.validated_data['password']

            user = authenticate(request, email = email, password = password)


            if user is None:
                return Response({'error': 'Invalid Email or Password!'}, status = status.HTTP_401_UNAUTHORIZED)
            
            
            if not user.invite_accepted and not user.is_superuser:
                return Response({'error': 'Activate account firstly through invite link!'}, status = status.HTTP_403_FORBIDDEN)

           
            tokens = get_tokens_for_user(user)

            return Response({'Message': 'Login Successfullu!', 'tokens': tokens, 'user': UserDetailSerializer(user).data}, status = status.HTTP_200_OK)


        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    



class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response({'Message': 'Logout Successfully!'})
        
        except Exception:
            return Response({'Error': 'Invalid Token'}, status = status.HTTP_400_BAD_REQUEST)
        

class UserListView(APIView):

    permission_classes = [IsAdmin]

    def get(self, request):

        users = User.objects.all().order_by('-created_at')
        serializer = UserListSerializer(users, many= True)
        return Response(serializer.data, status.HTTP_200_OK)
    


class UserDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get_user(self, user_id):

        try:
            return User.objects.get(id = user_id)
        except User.DoesNotExist:
            return None


    def get(self, request, user_id):
    
        if not request.user.is_admin and str(request.user.id) != str(user_id):
            return Response({'error': 'You can See only your profile!'}, status = status.HTTP_404_NOT_FOUND)
    
        
        user = self.get_user(user_id)

        if not user:
            return Response({'Error': 'User Not Found!'}, status = status.HTTP_404_NOT_FOUND)
                
        
        serializer = UserDetailSerializer(user)
        return Response(serializer.data)
    


class UserUpdateView(APIView):

    permission_classes = [IsAdmin]

    def put(self, request, user_id):

        try:
            user = User.objects.get(id = user_id)

        except User.DoesNotExist:
            return Response({'Error': 'User Not Found'}, status = status.HTTP_404_NOT_FOUND)
            
    
        serializer = UserDetailSerializer(

            user,
            data = request.data,
            partial = True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        

        return Response(
            serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    

    

class MyView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserDetailSerializer(request.user)
        return Response(serializer.data, status = status.HTTP_200_OK)
    

          