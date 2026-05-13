import csv

from django.core.management.base import BaseCommand

from phones.models import Phone


class Command(BaseCommand):
    help = 'Import phones from CSV'

    def handle(self, *args, **options):
        with open('phones.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            for row in reader:
                Phone.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'name': row['name'],
                        'image': row['image'],
                        'price': int(row['price']),
                        'release_date': row['release_date'],
                        'lte_exists': row['lte_exists'] == 'True',
                    }
                )

        self.stdout.write(self.style.SUCCESS('Phones imported'))