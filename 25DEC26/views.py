from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

from .models import abc1, abc2

# Create your views here.

from django.http import HttpResponse, JsonResponse
import json
def home(request):
    return render(request, 'index.html')


def hello(request):
    return HttpResponse('''This is my hello page
    <h1>this is my web app </h1>    
    ''')


def product(request):
    return redirect('/')

def navbar1(request):
    return redirect('/')


def contact(request):
    return redirect('/')

def about(request):
    num=90
    
    return render(request,'about.html',{
        'name': 'dp'
    })







def page2(request):
    return HttpResponse('''
thrgyfugwyewfyewfywegufyugeww

# <h1> this is my web app </h1>
# <del> this is my first django class </del>
# <img src="" alt="not found"/>
''')


def newpage(request):
    return HttpResponse("new page")


from django.http import HttpResponse

# 5DEC2026WORK
@csrf_exempt
def insert_data(request):
    if request.method == 'POST':
        data=json.loads(request.body)
        abc1.objects.create(id=data['id'], name=data['name'], email=data['email'],city=data['city'],
                            mobno=data['mobno'],contact=data['contact'])
    
    return JsonResponse({"done": "done"})

# 7DEC2026 WORK
@csrf_exempt
def get_data(request):
    data=list(abc1.objects.all().values())
    return JsonResponse(data,safe=False)



# 8DEC2026 WORK
@csrf_exempt
def update_data(request,id):
    if request.method == 'PUT':

        record = abc1.objects.get(id=id)
        get_record = json.loads(request.body)

        record.name = get_record['name']
        record.email = get_record['email']
        record.city = get_record['city']
        record.mobno = get_record['mobno']
        record.contact = get_record['contact']

        record.save()
        return HttpResponse("done")