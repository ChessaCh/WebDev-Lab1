from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import Profile, MataKuliah, Nilai
import random

class Command(BaseCommand):
    help = 'Creates test data for MataKuliah and Nilai models'

    def handle(self, *args, **kwargs):
        # Create test users if they don't exist
        # Create a dosen (lecturer)
        if not User.objects.filter(username='dosen1').exists():
            dosen = User.objects.create_user(
                username='dosen1',
                email='dosen1@example.com',
                password='password123',
                first_name='Dosen',
                last_name='Test'
            )
            Profile.objects.create(user=dosen, role='DOSEN')
            self.stdout.write(self.style.SUCCESS('Created dosen user'))
        else:
            dosen = User.objects.get(username='dosen1')
            self.stdout.write(self.style.SUCCESS('Using existing dosen user'))

        # Create some mahasiswa (students)
        students = []
        for i in range(1, 6):
            username = f'mahasiswa{i}'
            if not User.objects.filter(username=username).exists():
                student = User.objects.create_user(
                    username=username,
                    email=f'{username}@example.com',
                    password='password123',
                    first_name=f'Mahasiswa {i}',
                    last_name='Test'
                )
                Profile.objects.create(user=student, role='MAHASISWA')
                students.append(student)
                self.stdout.write(self.style.SUCCESS(f'Created student user {username}'))
            else:
                students.append(User.objects.get(username=username))
                self.stdout.write(self.style.SUCCESS(f'Using existing student user {username}'))

        # Create mata kuliah (courses)
        courses = [
            'Pemrograman Web',
            'Basis Data',
            'Algoritma dan Struktur Data',
            'Kecerdasan Buatan',
            'Jaringan Komputer'
        ]
        
        mata_kuliah_objects = []
        for course in courses:
            mata_kuliah, created = MataKuliah.objects.get_or_create(
                nama=course,
                dosen=Profile.objects.get(user=dosen)
            )
            mata_kuliah_objects.append(mata_kuliah)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created course {course}'))
            else:
                self.stdout.write(self.style.SUCCESS(f'Using existing course {course}'))

        # Create nilai (grades) for each student in each course
        semesters = ['Ganjil 2023/2024', 'Genap 2023/2024']
        
        # Clear existing grades to avoid duplicates
        Nilai.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('Cleared existing grades'))
        
        # Create new grades
        for student in students:
            for mata_kuliah in mata_kuliah_objects:
                for semester in semesters:
                    nilai = Nilai.objects.create(
                        mahasiswa=student.profile,
                        mata_kuliah=mata_kuliah,
                        nilai=random.randint(60, 100),
                        semester=semester
                    )
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Created grade for {student.username} in {mata_kuliah.nama} ({semester}): {nilai.nilai}'
                        )
                    )
        
        self.stdout.write(self.style.SUCCESS('Test data creation completed!'))