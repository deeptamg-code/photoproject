from django.contrib.auth.forms import UserCreationForm
from.models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    # same models as meta 
    # collecting information choose these certain information
    class Meta:
        model = CustomUser
        fields = ('username','email','password1','password2')
