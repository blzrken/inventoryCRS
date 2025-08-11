import json
import os
from django.core.management.base import BaseCommand
from inventory.models import InventoryItem

class Command(BaseCommand):
    help = 'Import inventory data from inv.json'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, default='inv.json', help='Path to inv.json file')

    def handle(self, *args, **options):
        file_path = options['file']
        if not os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f'File not found: {file_path}'))
            return
        with open(file_path, encoding='utf-8') as f:
            data = json.load(f)
        count = 0
        for entry in data[1:]:  # skip header row
            year_awarded = entry.get('__1', 0)
            try:
                year_awarded = int(year_awarded)
            except (ValueError, TypeError):
                year_awarded = 0
            item = InventoryItem(
                year_awarded=year_awarded,
                status=entry.get('__2', ''),
                project_name=entry.get('__3', ''),
                project_owner=entry.get('__4', ''),
                end_user=entry.get('__5', ''),
                contract_no=entry.get('__6', ''),
                service=entry.get('__7', ''),
                start_date=entry.get('__8', ''),
                end_date=entry.get('__9', ''),
            )
            item.save()
            count += 1
        self.stdout.write(self.style.SUCCESS(f'Successfully imported {count} inventory items.'))
