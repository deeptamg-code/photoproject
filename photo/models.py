from django.db import models

# Create your models here.

from accounts.models import CustomUser

# preparing two column table for the database 

class Category(models.Model):
    title = models.CharField(
        verbose_name= 'カテゴリ', # admin site ma display hune 
        max_length= 20
    )

    def __str__(self):
        return self.title  # admin site ma kono teburumei no hyoujisiyou

class PhotoPost(models.Model):
    user = models.ForeignKey(
        CustomUser,
        verbose_name= 'ユーザー',
        on_delete= models.CASCADE # CASCADE is the delete related all things 
    )

    category= models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete= models.PROTECT # protect only table for the future means delete all except table 

    )

    title = models.CharField(
        verbose_name='タイトル',
        max_length=200

    )
    
    comment = models.TextField(
        verbose_name='コメント'
    )

    image1 = models.ImageField(
        verbose_name='イメージ1',
        upload_to='photos'

    )

    image2 = models.ImageField(
        verbose_name='イメージ２',
        upload_to='photos',
        blank=True,
        null = True
    )

    posted_at = models.DateTimeField(
        verbose_name ='投稿日時',
        auto_now_add = True
    )

    def __str__(self):
        return self.title
    

