from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):

    def has_permission(self, request, view):

        return (

            request.user and
            request.user.is_authenticated and
            request.user.role == 'admin'
        )
    

class IsManagerOrAdminUser(BasePermission):

    def has_permission(self, request, view):

        return (

            request.user and
            request.user.is_authenticated and
            request.user.role in ['admin', 'manager']
            
            )
    

class IsRegularUser(BasePermission):

    def has_permission(self, request, view):

        return (

            request.user and
            request.user.is_authenticated
        )       
    

class IsOwnerOrAdminUser(BasePermission):

    def has_permission(self, request):

        return (

            request.user and
            request.user.is_authenticated
        )    
    
    def has_object_permission(self, request, obj):

        if request.user.role == 'admin':
            return True
        

        if hasattr(obj,'user'):
            return obj.user == request.user
        
        if hasattr(obj, 'created_by'):
            return obj.created_by == request.user
        
        return False
    

class IsReadOnly(BasePermission):

    def has_permission(self, request, view):

        return (

            request.user and
            request.user.is_authenticated and
            request.method in ['GET', 'HEAD', 'OPTIONS']
              
        )    
        