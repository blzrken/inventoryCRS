#!/usr/bin/env python
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_site.settings')
django.setup()

from inventory.models import InventoryItem

def verify_data():
    total_count = InventoryItem.objects.count()
    print(f"Total records in database: {total_count}")
    
    # Show some sample records
    print("\nSample records:")
    for item in InventoryItem.objects.all()[:5]:
        print(f"- {item.year_awarded}: {item.project_name[:60]}{'...' if len(item.project_name) > 60 else ''} ({item.status})")
    
    # Show status distribution
    print("\nStatus distribution:")
    statuses = InventoryItem.objects.values_list('status', flat=True).distinct()
    for status in statuses:
        count = InventoryItem.objects.filter(status=status).count()
        print(f"- {status}: {count} records")
    
    # Show year distribution
    print("\nYear distribution:")
    years = InventoryItem.objects.values_list('year_awarded', flat=True).distinct().order_by('year_awarded')
    for year in years:
        if year:  # Skip empty years
            count = InventoryItem.objects.filter(year_awarded=year).count()
            print(f"- {year}: {count} records")

if __name__ == "__main__":
    verify_data()
