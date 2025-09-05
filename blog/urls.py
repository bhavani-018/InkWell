from django.urls import path
from . import views
urlpatterns = [
   # path('', views.test),
    path('loginn/',views.loginn),
    path('',views.signup),
    path('home/',views.home),
    path('mypost/', views.myPost),
    path('newpost/', views.newPost),
    path('signout/', views.signout), 
    path('post/update/<int:post_id>/', views.updatePost, name='updatePost'),
    path('post/delete/<int:post_id>/', views.deletePost, name='deletePost'),
]
