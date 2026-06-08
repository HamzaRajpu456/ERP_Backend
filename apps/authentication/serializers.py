from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from.models import User, Role
from .utills import send_invitation_email



class InviteUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['email', 'role']


    def validate_email(self, value):

        if User.objects.filter(email = value).exists():
            raise serializers.ValidationError("A User with this email already exists.")
        
        return value
    

    def validate_role(self, value):

        valid_roles = [Role.ADMIN, Role.MANAGER, Role.USER]
        
        if not value in valid_roles:
            raise serializers.ValidationError("Invalid Role. Valid Roles are: admin, manager, user.")
        
        return value
    


    def create(self, validated_data):

        user = User.objects.create_user(

            email = validated_data['email'],
            role = validated_data['role'],
            password = None,
            invite_accepted = False            
        )

        send_invitation_email(user)

        return user
    



class AcceptInviteSerializer(serializers.Serializer):

    token = serializers.UUIDField()
    password = serializers.CharField(write_only = True, min_length = 8)
    confirm_password = serializers.CharField(write_only = True, min_length = 8)


    def validate_token(self, value):

        try:
            user = User.objects.get(invite_token = value)
            
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid Invitation Token.")

        return value
    

    def validate(self, value):

       password = value.get('password')
       confirm_password = value.get('confirm_password')

       if password != confirm_password:
           raise serializers.ValidationError("Password and Confirm Password do not match.")
       
       validate_password(password)
       
       return value
    


    def save(self):

        token = self.validated_data['token']
        password = self.validated_data['password']


        user = User.objects.get(invite_token = token)
        user.set_password(password)
        user.invite_accepted = True
        user.invite_token = None
        user.save()

        return user
    

        
       

class LoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only = True)



class UserDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model  = User
        fields = [

            'id',
            'email',
            'role',
            'is_active',
            'invite_accepted',

        ]         

        read_only_fields = ['id', 'invite_accepted']

        
class UserListSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [

            'id',
            'email',
            'role', 
            'is_active',
            'invite_accepted',

        ]      
