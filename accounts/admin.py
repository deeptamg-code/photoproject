from django.contrib import admin

# Register your models here.
from.models import CustomUser

#there is table with 13 types of input but want to apply 2 types of inform thats all
# that is userid and username only command on writring on below

class CustomUserAdmin(admin.ModelAdmin):
    list_display= ('id', 'username')
    list_display_links= ('id', 'username')

admin.site.register(CustomUser,CustomUserAdmin)
