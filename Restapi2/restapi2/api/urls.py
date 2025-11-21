from django.urls import path # type: ignore
from . import views


urlpatterns = [
    path('child1/',views.add_children,name='add-children'),
    path('child2/',views.show_children,name='show_children'),
    path('child3/<int:pk>/',views.update_children,name='update-children'),
    path('child4/<int:pk>/',views.delete_child,name='delete-child'),
    path('submit/',views.submit_form),
    path('shows/',views.show_data)
]

