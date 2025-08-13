from django.contrib.auth.models import User
from inventory.models import UserProfile

users = [
    ('dummy_level1', 'level1', 'dummy1@example.com', 'test1234'),
    ('dummy_level2', 'level2', 'dummy2@example.com', 'test1234'),
    ('dummy_level3', 'level3', 'dummy3@example.com', 'test1234'),
    ('dummy_admin', 'admin', 'dummy4@example.com', 'test1234'),
]

for username, role, email, pw in users:
    if not User.objects.filter(username=username).exists():
        u = User.objects.create_user(username=username, email=email, password=pw)
        up = u.userprofile
        up.role = role
        up.save()
print('Seeded dummy users.')
