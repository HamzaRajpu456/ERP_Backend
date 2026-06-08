from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import InviteUserView, AcceptInviteView, LoginView, LogoutView, UserDetailView, UserListView, UserUpdateView, MyView





urlpatterns = [

path('invite/', InviteUserView.as_view(), name = 'invite-new-user'),
path('accept-invite/', AcceptInviteView.as_view(), name = 'accept-invite'),
path('login/', LoginView.as_view(), name = 'login-user'),
path('logout/', LogoutView.as_view()),
path('token-refresh/', TokenRefreshView.as_view(), name = 'refresh-token'),
path('my-profile/', MyView.as_view(), name = 'My-profile'),
path('users/', UserListView.as_view(), name = 'users-list'),
path('users/<uuid:user_id>/', UserDetailView.as_view(), name = 'user detail'),
path('users/<uuid:user_id>/update/', UserUpdateView.as_view(), name = 'update-user'),

]