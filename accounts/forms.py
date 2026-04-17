from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

"""This form is used for creating new users"""
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('name',)

"""This form is used for updating users"""
class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = UserChangeForm.Meta.fields