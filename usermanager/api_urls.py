from django.urls import path
from usermanager import api

app_name = 'userapi'

urlpatterns = [
    path(
        'api/user/',
        api.GetUser.as_view(),
        name='get',
    ),
    path(
        'api/user/update/',
        api.UpdateUser.as_view(),
        name='update',
    ),
    path(
        'api/user/register/',
        api.RegisterUser.as_view(),
        name='register',
    ),
]
