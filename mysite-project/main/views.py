from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model, login, logout, authenticate

def signup(request):
    # if the folder is empty
    if request.method == 'GET':
        # return the empty form
        return render(request, 'registration/signup.html',
                      {'form': UserCreationForm()})
    else:
        # gets the form filled by POST request
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            authenticate(username=username, password=raw_password)
            # if all checks ok we login by getting the user and login
            user = get_user_model().objects.get(username=username)
            login(request, user)
            # return to homepage
            return render(request,'main/base.html')
        else:
            # error and return to empty login form with the errors
            error = form.errors
            return render(request, 'registration/signup.html', {'form':UserCreationForm(), 'error': error})
        










        