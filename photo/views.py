from django.shortcuts import render
#from django .views.generic import TemplateView
from django .views.generic import TemplateView, ListView, DetailView,DeleteView

from django.views.generic import CreateView
from django.urls import reverse_lazy
from.forms import PhotoPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from.models import PhotoPost


#class IndexView(TemplateView):
class IndexView(ListView):
    template_name = 'index.html'
    queryset = PhotoPost.objects.all().order_by('-posted_at')
    # new updatewise orderwise will be shown first

    paginate_by = 3

@method_decorator(login_required,name='dispatch')
# two way authentication security for safety 
# if you want to upload photo you have to login first 
class CreatePhotoView(CreateView):
    form_class= PhotoPostForm
    template_name = 'post_photo.html'
    success_url = reverse_lazy('photo:post_done')

    def form_valid(self,form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()

        return super().form_valid(form)
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'

class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = PhotoPost.objects.filter(category_id=category_id).order_by('-posted_at')
        return categories
    
    
class UserView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):# inquire to database 
        user_id = self.kwargs['user']
        user_list = PhotoPost.objects.filter(user_id=user_id).order_by('-posted_at')
        return user_list
    
class DetailView(DetailView):
    template_name = 'detail.html'
    model = PhotoPost

class MypageView(ListView):
    template_name = 'mypage.html'
    paginate_by = 3
    def get_queryset(self):
        queryset = PhotoPost.objects.filter(user=self.request.user).order_by('-posted_at')
        return queryset
    
class PhotoDeleteView(DeleteView):
    model = PhotoPost
    template_name = 'photo_delete.html'
    success_url = reverse_lazy('photo:mypage')

    def delete(self,request,*args,**kwargs):
        return super().delete(request,*args,**kwargs)