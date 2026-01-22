from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from myapp.models import Disease, WaterSource

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate initial data for the water-borne disease system'

    def handle(self, *args, **options):
        # Create water sources
        water_sources = [
            {
                'name': 'tap_water',
                'description': 'Water supplied through municipal tap systems',
                'risk_level': 'Low'
            },
            {
                'name': 'well_water',
                'description': 'Water drawn from wells',
                'risk_level': 'Medium'
            },
            {
                'name': 'river_water',
                'description': 'Water from rivers and streams',
                'risk_level': 'High'
            },
            {
                'name': 'lake_water',
                'description': 'Water from lakes',
                'risk_level': 'High'
            },
            {
                'name': 'groundwater',
                'description': 'Underground water sources',
                'risk_level': 'Medium'
            },
            {
                'name': 'rainwater',
                'description': 'Collected rainwater',
                'risk_level': 'Medium'
            },
            {
                'name': 'bottled_water',
                'description': 'Commercially bottled water',
                'risk_level': 'Low'
            },
        ]

        for source in water_sources:
            WaterSource.objects.get_or_create(
                name=source['name'],
                defaults={
                    'description': source['description'],
                    'risk_level': source['risk_level']
                }
            )
        self.stdout.write(self.style.SUCCESS('Created water sources'))

        # Create diseases
        diseases = [
            {
                'name': 'Cholera',
                'description': 'A serious infectious disease caused by the bacterium Vibrio cholerae',
                'symptoms': 'Severe watery diarrhea, vomiting, dehydration, low blood pressure, rapid heartbeat',
                'prevention': 'Boil water before drinking, practice good hygiene, avoid raw foods',
                'treatment': 'Oral or intravenous rehydration therapy, antibiotics if severe',
                'transmission': 'Ingestion of contaminated water or food',
                'severity': 'High'
            },
            {
                'name': 'Typhoid',
                'description': 'An infection caused by the bacterium Salmonella typhi',
                'symptoms': 'High fever, headache, abdominal pain, weakness, rash',
                'prevention': 'Use clean water, vaccinate, practice proper sanitation',
                'treatment': 'Antibiotics such as fluoroquinolones, rest, fluids',
                'transmission': 'Contaminated water and food',
                'severity': 'High'
            },
            {
                'name': 'Hepatitis A',
                'description': 'Inflammation of the liver caused by hepatitis A virus',
                'symptoms': 'Jaundice, fatigue, fever, nausea, vomiting, abdominal pain',
                'prevention': 'Vaccination, clean water, hand hygiene, food safety',
                'treatment': 'Supportive care, rest, proper nutrition, avoid alcohol',
                'transmission': 'Fecal-oral route, contaminated water and food',
                'severity': 'Medium'
            },
            {
                'name': 'Dysentery',
                'description': 'Infection of the intestines causing severe diarrhea',
                'symptoms': 'Bloody diarrhea, abdominal cramps, fever, tenesmus',
                'prevention': 'Clean water, sanitation, hand hygiene, food safety',
                'treatment': 'Fluid replacement, antibiotics, anti-motility agents if needed',
                'transmission': 'Contaminated water, poor sanitation',
                'severity': 'High'
            },
            {
                'name': 'Giardiasis',
                'description': 'Intestinal infection caused by Giardia lamblia parasite',
                'symptoms': 'Watery diarrhea, abdominal cramps, nausea, weight loss',
                'prevention': 'Boil water, filter water, hand hygiene, avoid contaminated food',
                'treatment': 'Metronidazole or tinidazole, supportive care',
                'transmission': 'Contaminated water and food',
                'severity': 'Medium'
            },
            {
                'name': 'Cryptosporidiosis',
                'description': 'Parasitic infection affecting the small intestine',
                'symptoms': 'Watery diarrhea, cramping, nausea, fever, weight loss',
                'prevention': 'Filter water, proper sanitation, personal hygiene',
                'treatment': 'Supportive care, antiparasitic medications for severe cases',
                'transmission': 'Contaminated water, fecal-oral route',
                'severity': 'Medium'
            },
            {
                'name': 'Rotavirus',
                'description': 'Viral infection causing gastroenteritis',
                'symptoms': 'Watery diarrhea, vomiting, fever, abdominal pain',
                'prevention': 'Vaccination, clean water, proper sanitation, hand hygiene',
                'treatment': 'Oral rehydration therapy, supportive care',
                'transmission': 'Contaminated water and food, fecal-oral route',
                'severity': 'Medium'
            },
            {
                'name': 'Norovirus',
                'description': 'Highly contagious viral infection of the stomach and intestines',
                'symptoms': 'Sudden vomiting, diarrhea, stomach cramps, fatigue',
                'prevention': 'Hand hygiene, disinfect surfaces, separate infected individuals',
                'treatment': 'Oral rehydration, rest, supportive care',
                'transmission': 'Contaminated food and water, person-to-person contact',
                'severity': 'Medium'
            },
            {
                'name': 'Schistosomiasis',
                'description': 'Parasitic infection from contact with contaminated water',
                'symptoms': 'Rash, fever, chills, cough, abdominal pain, diarrhea',
                'prevention': 'Avoid contaminated water, sanitation improvements, water treatment',
                'treatment': 'Praziquantel, supportive care',
                'transmission': 'Contact with contaminated freshwater',
                'severity': 'Medium'
            },
            {
                'name': 'Campylobacteriosis',
                'description': 'Bacterial infection of the gastrointestinal tract',
                'symptoms': 'Diarrhea, cramping, fever, bleeding, muscle pain',
                'prevention': 'Proper food handling, clean water, sanitation',
                'treatment': 'Antibiotics, fluid replacement, supportive care',
                'transmission': 'Contaminated food and water',
                'severity': 'Medium'
            },
        ]

        for disease in diseases:
            Disease.objects.get_or_create(
                name=disease['name'],
                defaults={
                    'description': disease['description'],
                    'symptoms': disease['symptoms'],
                    'prevention': disease['prevention'],
                    'treatment': disease['treatment'],
                    'transmission': disease['transmission'],
                    'severity': disease['severity']
                }
            )
        self.stdout.write(self.style.SUCCESS('Created diseases'))

        # Create test users
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@test.com', 'test@1234')
            self.stdout.write(self.style.SUCCESS('Created admin user'))

        if not User.objects.filter(username='patient1').exists():
            User.objects.create_user(
                username='patient1',
                email='patient1@test.com',
                password='test@1234',
                first_name='John',
                last_name='Doe',
                role='patient'
            )
            self.stdout.write(self.style.SUCCESS('Created test patient'))

        if not User.objects.filter(username='doctor1').exists():
            User.objects.create_user(
                username='doctor1',
                email='doctor1@test.com',
                password='test@1234',
                first_name='Jane',
                last_name='Smith',
                role='doctor',
                specialization='Infectious Diseases',
                license_number='MD12345'
            )
            self.stdout.write(self.style.SUCCESS('Created test doctor'))

        self.stdout.write(self.style.SUCCESS('Successfully populated initial data'))
