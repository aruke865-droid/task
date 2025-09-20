from django.urls import path
from .views import TaskListCreateView, TaskRUDV

urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRUDV.as_view(), name='task-detail'),
]
