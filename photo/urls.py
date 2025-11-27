from django.urls import path
from.import views

# reverse app name 
app_name='photo'

#each view path 
urlpatterns=[
    path('',
         views.IndexView.as_view(),
         name = 'index'
         ),

    path('mypage/',
         views.MypageView.as_view(),
         name = 'mypage'

    ),

    path(
        'post/',
        views.CreatePhotoView.as_view(),
        name = 'post'
    ),

    path(
        'post_done/',
        views.PostSuccessView.as_view(),
        name = 'post_done'
    ),
    # based on category id view path
    path('photos/<int:category>/', # int for giving numbers
         views.CategoryView.as_view(),
         name ='photos_cat'
    ),
    # based on user id view path
    path('user_list/<int:user>/',
         views.UserView.as_view(),
         name ='user_list'
    ),
    # detail view for each photo path based on primary key 
    path('photo-detail/<int:pk>/',
         views.DetailView.as_view(),
         name = 'photo_detail',
    ),

    path('photo/<int:pk>/delete/',
         views.PhotoDeleteView.as_view(),
         name='photo_delete'
     ),

    
]