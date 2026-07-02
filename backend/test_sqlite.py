import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vishleshan_backend.settings')
django.setup()
from api.models import ApplicantRoundAttempt
print("Attempts count:", ApplicantRoundAttempt.objects.all().count())
for a in ApplicantRoundAttempt.objects.all()[:10]:
    print("Token in DB:", a.access_token)
