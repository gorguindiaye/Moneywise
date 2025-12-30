from django.test import Client
import json

c = Client()
payload = {
    'first_name': 'Auto',
    'last_name': 'Tester',
    'email': 'autotest+1@example.com',
    'password': 'ComplexPass123!',
    'password2': 'ComplexPass123!'
}

resp = c.post('/api/auth/register/', json.dumps(payload), content_type='application/json')
print('STATUS:', resp.status_code)
print('RESPONSE:', resp.content.decode())

# Verify user exists
from django.contrib.auth import get_user_model
User = get_user_model()
q = User.objects.filter(email=payload['email'])
print('EXISTS:', q.exists())
if q.exists():
    print('USER:', list(q.values('id','email','first_name','last_name')))
