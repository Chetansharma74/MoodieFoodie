from django.urls import re_path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'seller'

urlpatterns=[
    re_path(r"^seller_form/$", views.seller_form.as_view(), name="seller_form"),
]
