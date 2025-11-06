from django.contrib import admin
from django.urls import path, include
from app1 import views
from rest_framework.routers import DefaultRouter

#creating router object
router = DefaultRouter()

#register StudentViewSetClass with router
router.register('studata', views.StudentViewData, basename='student')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]
