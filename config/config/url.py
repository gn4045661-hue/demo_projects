from django.contrib import admin
from django.urls import path
from tasks.views import task_board, create_task_web, delete_task, toggle_task, update_task

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', task_board, name='task_board'),
    path('create-web/', create_task_web, name='create_task_web'),
    path('delete/<int:pk>/', delete_task, name='delete_task'),
    path('toggle/<int:pk>/', toggle_task, name='toggle_task'),
    path('update/<int:pk>/', update_task, name='update_task'),
]