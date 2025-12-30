import os
import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneywise_api.settings')
import django
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()
q = User.objects.filter(email='autotest+1@example.com')
print('exists=', q.exists())
print(list(q.values('id','email','first_name','last_name','date_joined')))
