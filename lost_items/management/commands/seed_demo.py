from django.core.management.base import BaseCommand
from lost_items.models import Category, LostItem
from found_items.models import FoundItem
from datetime import date
class Command(BaseCommand):
    help = 'Create sample categories and posts without duplicates.'
    def handle(self, *args, **options):
        for name in ['Electronics', 'Books', 'ID Card', 'Wallet', 'Keys', 'Others']:
            Category.objects.get_or_create(name=name)
        category = Category.objects.get(name='Electronics')
        for model, name, location, day in [(LostItem, 'Calculator', 'CSE Lab', 8), (FoundItem, 'Scientific Calculator', 'Library', 9)]:
            model.objects.get_or_create(name=name, location=location, defaults={'category': category, 'description': 'Sample calculator report for demonstration.', 'date': date(2026, 12, day), 'contact': 'student@example.com', 'image': 'items/calculator.png'})
        self.stdout.write(self.style.SUCCESS('Demo data ready.'))
