from django.urls import path,include
from .views import all_users,user_detail



urlpatterns = [
    # path('signup',signup.as_view(),name='signup'),
    path('allusers',all_users,name='allusers'),
    path('alluser/<int:pk>/',user_detail,name='user_detail'),
    
]
