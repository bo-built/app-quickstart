from django.conf import settings
from django.db import IntegrityError
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

from usermanager import serializers, services


class RegisterUser(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = serializers.UserProfileSerializer(data=request.data)

        if serializer.is_valid():
            data = serializer.validated_data
            data.pop('confirm_password', None)
            try:
                if settings.APP_USER_SETTINGS['use_username']:
                    services.create_user_with_username(**data)
                else:
                    data.pop('username', None)  # in case username is there
                    services.create_user_with_email(**data)

            except IntegrityError:
                # safeguard race condition - it is technically possible that inbetween
                # validation and database save, a username gets taken
                return Response(
                    {
                        'status': 'error',
                        'message': 'An account with that email or username already exists.',
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            return Response(
                {
                    'status': 'success',
                    'message': 'user registration complete',
                },
                status=status.HTTP_201_CREATED,
            )

        else:
            return Response(
                {
                    'status': 'data error',
                    'message': serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST
            )


'''
{
'email': 'test@admin.com',
'username': 'myname',
'first_name': 'bo',
'last_name': 'morin',
'password': '1asdfpass'
}
'''