from django.urls import path
from usermanager import api

app_name = 'userapi'

urlpatterns = [
    path(
        'user/api/register/',
        api.RegisterUser.as_view(),
        name='register',
    ),
]
