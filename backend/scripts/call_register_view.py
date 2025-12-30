import os
import sys
import django
from pathlib import Path
import uuid
import json
import traceback

# Ensure project root on path
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneywise_api.settings')
django.setup()

from rest_framework.test import APIRequestFactory
from accounts.views import RegisterView

unique = str(uuid.uuid4())[:8]
email = f'autotest+{unique}@example.com'

payload = {
    'first_name': 'Auto',
    'last_name': 'Tester',
    'email': email,
    'password': 'ComplexPass123!',
    'password2': 'ComplexPass123!'
}

factory = APIRequestFactory()
request = factory.post('/api/auth/register/', payload, format='json')

try:
    view = RegisterView.as_view()
    response = view(request)
    # If response is not rendered, render it
    try:
        data = response.data
    except Exception:
        data = response.rendered_content if hasattr(response, 'rendered_content') else str(response)
    print('STATUS:', response.status_code)
    print('DATA:', data)
except Exception:
    print('EXCEPTION:')
    traceback.print_exc()
