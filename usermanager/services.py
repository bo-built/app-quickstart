from django.contrib.auth.models import User
from django.db import transaction
from django.conf import settings

from usermanager.models import AppUser


def email_is_unique(email) -> bool:
    return not AppUser.objects.filter(indexed_email=email.strip().lower()).exists()


def username_is_unique(username) -> bool:
    return not AppUser.objects.filter(indexed_username=username.strip().lower()).exists()


def validate_password_strength(password) -> list[str]:
    errors = []
    min_length = settings.APP_USER_SETTINGS['password_min_length']

    # these requirements are always enforced:
    if len(password) < min_length:
        errors.append('Password must be at least {} characters'.format(min_length))
    if any(c.isspace() for c in password):
        errors.append('Password cannot have spaces')

    # these requirements are conditional on settings
    if settings.APP_USER_SETTINGS['strict_password_enforcement']:
        if not any(c.isupper() for c in password):
            errors.append('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in password):
            errors.append('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in password):
            errors.append('Password must contain at least one number')
        if not any(not c.isalnum() and not c.isspace() for c in password):
            errors.append('Password must contain at least one special character')
    return errors


@transaction.atomic
def create_user_with_email(*, first_name, last_name, email, password) -> User:
    user = User.objects.create_user(
        first_name=first_name.strip(),
        last_name=last_name.strip(),
        email=email.strip(),
        username=email.strip(),
        password=password,
    )

    AppUser.objects.create(
        user=user,
        indexed_email=user.email.lower(),
        indexed_username=user.email.lower(),
    )

    return user


@transaction.atomic
def create_user_with_username(*, first_name, last_name, email, username, password) -> User:
    user = User.objects.create_user(
        first_name=first_name.strip(),
        last_name=last_name.strip(),
        email=email.strip(),
        username=username.strip(),
        password=password,
    )

    AppUser.objects.create(
        user=user,
        indexed_email=user.email.lower(),
        indexed_username=user.username.lower(),
    )

    return user


def find_user_by_username(username) -> User:
    appuser = AppUser.objects.filter(
        indexed_username=username.strip().lower()
    ).select_related('user').first()

    return appuser.user if appuser else None


def find_user_by_email(email) -> User:
    appuser = AppUser.objects.filter(
        indexed_email=email.strip().lower()
    ).select_related('user').first()

    return appuser.user if appuser else None
