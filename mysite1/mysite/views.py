import os
from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse
from collections import *
def index(request):
    return render(request,"index.html")
def analyzer(request):
    djtext=request.POST.get('text','default')
    punc=request.POST.get('removepunc','off')
    content=request.POST.get('capitalize','off')
    newline=request.POST.get('newlineremover','off')
    count=request.POST.get('charactercount','off')
    punctuations='''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''
    analyzed=""
    params={}
    if punc=="on":
        temp=''
        for char in djtext:
            if char not in punctuations:
                temp+=char
        analyzed=temp
    if content=="on":
        temp=''
        for char in analyzed:
            temp+=char.upper()
        analyzed=temp
    if newline=="on":
        for char in analyzed:
            if char !="\n":
                analyzed+=char
    if count == "on":
        temp = defaultdict(int)
        for char in analyzed:
            temp[char] += 1
        params["char_count"] = dict(temp)
    params = {"puncuation": "character count", "analyzed_text":analyzed}
    if punc!="on" and content!="on" and newline!="on" and count!="on":
        return HttpResponse("error")
    return render(request,"analyze.html",params)
