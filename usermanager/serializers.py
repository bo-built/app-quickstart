from rest_framework import serializers
from django.conf import settings

from usermanager import services


class UserProfileSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    email = serializers.EmailField(max_length=255)
    username = serializers.CharField(max_length=150, required=False)
    password = serializers.CharField(
        min_length=settings.APP_USER_SETTINGS['password_min_length'],
        write_only=True
    )
    confirm_password = serializers.CharField(
        min_length=settings.APP_USER_SETTINGS['password_min_length'],
        write_only=True
    )

    def validate(self, attrs):
        if not settings.APP_USER_SETTINGS['use_username'] and not attrs.get("username"):
            raise serializers.ValidationError({"username": "This field is required."})
        if attrs.get("password") != attrs.get("confirm_password"):
            raise serializers.ValidationError({
                "confirm_password": "Password fields didn't match."
            })
        return attrs

    def validate_email(self, value):
        if not services.email_is_unique(value):
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_username(self, value):
        if not services.username_is_unique(value):
            raise serializers.ValidationError("A user with this username already exists.")
        return value

    def validate_password(self, value):
        errors = services.validate_password_strength(value)
        if errors:
            raise serializers.ValidationError(
                "Password must contain: {}".format(
                    ', '.join(errors)
                )
            )
        return value


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)
    password = serializers.CharField(min_length=8, write_only=True)
