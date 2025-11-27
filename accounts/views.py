from django.shortcuts import render
# Create your views here.
from django.views.generic import CreateView, TemplateView
# send information on admin site
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'signup.html'
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self,form):
        # collected information through form 
        user = form.save()
        # create user ownself
        self.object = user 
        # for the valid information only 
        return super().form_valid(form)
    
class SignUpSuccessView(TemplateView):
    # display only one html file 
    template_name = 'signup_success.html'
