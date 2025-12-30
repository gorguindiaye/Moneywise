import os
import sys
import django
from pathlib import Path

# Ensure project root is in sys.path so `moneywise_api` package can be imported
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneywise_api.settings')
django.setup()

from accounts.serializers import UserRegistrationSerializer

payload = {
    'first_name': 'Auto',
    'last_name': 'Tester',
    'email': 'autotest+1@example.com',
    'password': 'ComplexPass123!',
    'password2': 'ComplexPass123!'
}

serializer = UserRegistrationSerializer(data=payload)
valid = serializer.is_valid()
print('is_valid =', valid)
print('errors =', serializer.errors)
if valid:
    user = serializer.save()
    print('created user id=', user.id, 'email=', user.email)
