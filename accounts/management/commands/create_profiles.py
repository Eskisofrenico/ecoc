"""
Management command to create UserProfile for existing users
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile


class Command(BaseCommand):
    help = 'Create UserProfile for users that don\'t have one'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating missing UserProfiles...')
        
        created_count = 0
        for user in User.objects.all():
            try:
                profile = user.userprofile
                self.stdout.write(f'  User {user.username} already has profile')
            except UserProfile.DoesNotExist:
                UserProfile.objects.create(user=user)
                self.stdout.write(self.style.SUCCESS(f'  [OK] Created profile for user: {user.username}'))
                created_count += 1
        
        if created_count == 0:
            self.stdout.write(self.style.SUCCESS('\nAll users already have profiles!'))
        else:
            self.stdout.write(self.style.SUCCESS(f'\n[SUCCESS] Created {created_count} profile(s)'))
