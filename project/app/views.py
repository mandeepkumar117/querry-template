from django.shortcuts import render
from app.models import Student

# Create your views here.
# data=Student.objects.create(stu_name='pankaj',stu_email='pankaj@12345gmail.com',stu_contact=656562655,stu_add='lehariya shariya')
# print(data)

def myalldata(request):
    # x=Student.objects.all()
    s=Student.objects.filter(stu_name="sanju raja")

    data={
        'data':s.values()
    }
    return render(request,'mydata.html',data)
def firstdata(request):
    data=Student.objects.first()
    print(data)
    print(data.id)
    print(data.stu_name)
    print(data.stu_email)
    print(data.stu_contact)


def alldata(request):
    data=Student.objects.all()
    print(data)
def myfilter(request):
    data=Student.objects.filter(stu_name='rahul')
    print(data)

def getdata(request):
    data=Student.objects.get(id=4)
    print(data)

def lastdata(request):
    data=Student.objects.last()
    print(data)
    print(data.id)
    print(data.stu_name)
    print(data.stu_email)
    print(data.stu_contact)


def orderby(request):
    data=Student.objects.order_by('id')
    print(data)

def mydata(request):
    data=Student.objects.all()[0:5]
    print(data)

def exclude(requst):
    data=Student.objects.exclude()  
    print(data)
    print(type(data))




