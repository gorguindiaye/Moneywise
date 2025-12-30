import os
import sys
import django
from pathlib import Path
import uuid
import json

# Ensure project root on path
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneywise_api.settings')
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model

unique = str(uuid.uuid4())[:8]
email = f'autotest+{unique}@example.com'

payload = {
    'first_name': 'Auto',
    'last_name': 'Tester',
    'email': email,
    'password': 'ComplexPass123!',
    'password2': 'ComplexPass123!'
}

c = Client()
resp = c.post('/api/auth/register/', json.dumps(payload), content_type='application/json')
print('STATUS:', resp.status_code)
print('RESPONSE:', resp.content.decode())

User = get_user_model()
q = User.objects.filter(email=email)
print('EXISTS:', q.exists())
if q.exists():
    print('USER:', list(q.values('id','email','first_name','last_name')))
