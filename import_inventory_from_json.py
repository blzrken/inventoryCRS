import json
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_site.settings')
django.setup()

from inventory.models import InventoryItem

# Path to your JSON file
JSON_PATH = 'Copy of testinv(1).json'

# Mapping from JSON keys to model fields
FIELD_MAP = {
    'YEAR AWARDED': 'year_awarded',
    'STATUS': 'status',
    'PROJECT NAMES ': 'project_name',
    'PROJECT OWNER': 'project_owner',
    'END USER': 'end_user',
    'CONTRACT / PO NO': 'contract_no',
    'SERVICE': 'service',
    'START DATE': 'start_date',
    'END DATE': 'end_date',
}

def flush_and_seed():
    # Flush all inventory items
    InventoryItem.objects.all().delete()
    print('Flushed all InventoryItem records.')
    
    # Load JSON
    with open(JSON_PATH, encoding='utf-8') as f:
        data = json.load(f)
    count = 0
    for entry in data:
        model_kwargs = {}
        for json_key, model_key in FIELD_MAP.items():
            model_kwargs[model_key] = entry.get(json_key, '').strip() if isinstance(entry.get(json_key, ''), str) else entry.get(json_key, '')
        # Handle year_awarded as int
        if 'year_awarded' in model_kwargs:
            try:
                model_kwargs['year_awarded'] = int(model_kwargs['year_awarded'])
            except Exception:
                model_kwargs['year_awarded'] = 0
        InventoryItem.objects.create(**model_kwargs)
        count += 1
    print(f'Seeded {count} inventory items.')

if __name__ == '__main__':
    flush_and_seed()
