from django.urls import path # type: ignore
from . import views



urlpatterns = [
    path('submit/',views.submit_form),
    path('shows/',views.show_data),
    path('forms/',views.formdata,name="formdata")
]

