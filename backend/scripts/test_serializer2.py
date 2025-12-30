import os
import sys
import django
from pathlib import Path
import uuid

# Ensure project root on path
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneywise_api.settings')
django.setup()

from accounts.serializers import UserRegistrationSerializer

unique = str(uuid.uuid4())[:8]
email = f'autotest+{unique}@example.com'

payload = {
    'first_name': 'Auto',
    'last_name': 'Tester',
    'email': email,
    'password': 'ComplexPass123!',
    'password2': 'ComplexPass123!'
}

serializer = UserRegistrationSerializer(data=payload)
valid = serializer.is_valid()
print('email used:', email)
print('is_valid =', valid)
print('errors =', serializer.errors)
if valid:
    user = serializer.save()
    print('created user id=', user.id, 'email=', user.email)
