from django.urls import path
from . import views
urlpatterns = [
    path('', views.task_board, name='task_board'),
    path('create/', views.create_task_web, name='create_task_web'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('update/<int:task_id>/', views.update_task, name='update_task'),
    path('meesho/', views.meesho_page, name='meesho_page'),
    path('diary/', views.diary_page, name='diary_page'),
]

