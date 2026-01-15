from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",StudentListPage,name="std"),
    path("addstudent/",addstudent,name="addstudent"),
    path("deleteStudent/<str:id>",deleteStudent,name="deleteStudent"),
    path("editStudent/<str:id>",editStudent,name="editStudent")

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
