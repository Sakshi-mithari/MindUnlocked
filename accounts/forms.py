
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    role = forms.ChoiceField(
        choices=[
            ("reader", "Reader"),
            ("author", "Author"),
        ],
        widget=forms.RadioSelect,
        initial="reader",
        label="Choose your account type"
    )

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=commit)

        if commit:
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = self.cleaned_data["role"]
            profile.author_approved = False
            profile.save()

        return user


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ("bio", "avatar", "website")
