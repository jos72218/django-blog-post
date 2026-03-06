from django.urls import path

from django.contrib.auth import views as auth_views

from .import views


urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('uploads/', views.uploads, name='uploads'),
    path('delete_page/<pk>/', views.delete_page, name='delete_page'),
    path('delete_confirm/<pk>/', views.delete_confirm, name='delete_confirm'),
    path('edit/<pk>/', views.editz, name='editz'),
    path('post/<pk>/', views.post_detail, name='post_detail'),
    path('like/<pk>/', views.like_post, name='like_post'),
    path('comment/<pk>/', views.add_comment, name='add_comment'),

    path('reset_password/', auth_views.PasswordResetView.as_view(template_name='accounts/password_reset.html'), name='reset_password'),

    path('reset_password_sent/', auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_sent.html'), name='password_reset_done'),

    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='accounts/password_reset_form.html'), name='password_reset_confirm'),

    path('reset_password_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_done.html'), name='password_reset_complete'),
]
