
from django.contrib import admin
from django.urls import path
from testapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.Home),
    path("students",views.student_data),
    path("studentsjson",views.student_json_data)
]
