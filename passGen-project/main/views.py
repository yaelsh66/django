from django.shortcuts import render
import random


# The def we return to main page
def home(request):
    context = {'message': 'This is the dict message to you'}
    return render(request, 'main/home.html', context)


def password(request):
    password = ''
    length = int(request.GET.get('length', 10))
    chars = list('abcdefghijklmnopqrstuvwxyz')
    upper = -1
    isupper = False
    special = -1
    isspecial = False
    if request.GET.get('upper'):
        upper = len(chars)-1
        isupper = True
        uplist = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        chars.extend(uplist)
    if request.GET.get('special'):
        special = len(chars)-1
        isspecial = True
        speclist = list('!@#$%^&*?><":;')
        chars.extend(speclist)
    for i in range(length):
        c = random.choice(chars)
        password += c
        if isupper:
            if c in uplist:
                isupper = False
        if isspecial:
            if c in speclist:
                isspecial = False
    if isupper:
        chars[random.choice(chars)] = random.choice(uplist)
    if isspecial:
        chars[random.choice(chars)] = random.choice(speclist)

    context = {'password': password}
    return render(request, 'main/password.html', context)
