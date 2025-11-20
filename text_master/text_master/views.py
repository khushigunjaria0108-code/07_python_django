from django.shortcuts import render
def index(request):
    return render(request,'index.html')
def analyze(request):
    text1=request.GET.get('text1')
    upper=request.GET.get('upper','off')
    lower=request.GET.get('lower','off')
    capitalize=request.GET.get('capitalize','off')
    title=request.GET.get('title','off')
    strip=request.GET.get('strip','off')
    replace=request.GET.get('replace','off')
    text1=request.GET.get('text1','')
    text2=request.GET.get('text2','')
    if upper == 'on':
        parmas={'text1':text1.upper()}
    elif lower == 'on':
        parmas={'text1':text1.lower()}
    elif capitalize == 'on':
        parmas={'text1':text1.capitalize()}
    elif title == 'on':
        parmas={'text1':text1.title()}
    elif strip == 'on':
        parmas={'text1':text1.strip()}
    elif replace == 'on':
        parmas={'text1':text1.replace(text1,text2)}
    else:
        parmas={'text1':text1}
    return render(request,'analyze.html',parmas)