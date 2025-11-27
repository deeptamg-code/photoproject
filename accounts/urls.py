from django.urls import path 
from. import views 
# django already have log in view and logout view as a sample

from django.contrib.auth import views as auth_views

app_name = 'accounts'

urlpatterns= [
    # sign up view
    # sign up successful
    path('signup/',
         views.SignUpView.as_view(),
         name = 'signup'),

    path('sign_success/',
         views.SignUpSuccessView.as_view(),
         name = 'signup_success'),

     path('login/',
          #auth_views.LoginView.as_view(template_name = 'login.html') if you want your own view then you can use this code 
          auth_views.LoginView.as_view(template_name = 'login.html'), # as django's view 
          name = 'login'),

     path('logout/',
          #auth_views.LogoutView.as_view(template_name = 'logout.html') if you want your own view then you can use this code 
          auth_views.LogoutView.as_view(template_name = 'logout.html'), # as django's view 
          name = 'logout'),
     


]