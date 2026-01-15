from django.shortcuts import render,redirect
from myApp.models import StudentClass

def StudentListPage(request):

    all_student=StudentClass.objects.all()

    context={
        'students':all_student
    }

    return render(request,"StudentList.html",context)




def addstudent(request):

    if request.method=="POST":
        name=request.POST.get("Name")
        city=request.POST.get("City")
        dob=request.POST.get("DOB")
        details=request.POST.get("details")

        StudentClass(
            Name=name,
            City=city,
            DOB=dob,
            Details=details,
        ).save()

        return redirect("std")
    
    return render(request,"addstudent.html")



def deleteStudent(req,id):

    StudentClass.objects.get(id=id).delete()

    return redirect("std")

def editStudent(req, id):
    data = StudentClass.objects.get(id=id)

    if req.method == "POST":
        data.Name = req.POST.get("Name")
        data.City = req.POST.get("City")
        data.DOB = req.POST.get("DOB")
        data.Details = req.POST.get("details")

        data.save()
        return redirect("std")

    context = {
        'StudentData': data
    }

    return render(req, "editStudent.html", context)

