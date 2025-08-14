from django.shortcuts import render
from django.http import JsonResponse
from testapp.models import Student_Info


def Home(request):
    return render(request,"app/home.html")


def student_data(request):
    stud_data=Student_Info.objects.all()
    stud_dict={"students":stud_data}
    return render(request,"app/students.html",context=stud_dict)

def student_json_data(request):
    stud_json=Student_Info.objects.all().values("id","Name","Age","Course","College_Name")
    return JsonResponse(list(stud_json),safe=False)