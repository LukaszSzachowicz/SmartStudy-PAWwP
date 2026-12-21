from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class CoreApiTests(APITestCase):
    def setUp(self):
        self.register_url = '/api/v1/auth/register/'
        self.login_url = '/api/v1/auth/login/'
        self.me_url = '/api/v1/users/me/'
        self.subjects_url = '/api/v1/subjects/'
        self.tasks_url = '/api/v1/tasks/'

    def test_full_mvp_flow(self):
        # 1. Rejestracja
        reg_res = self.client.post(
            self.register_url,
            {
                'username': 'jan_student',
                'email': 'jan@smartstudy.pl',
                'password': 'StrongPassword123!',
            },
            format='json',
        )
        self.assertEqual(reg_res.status_code, status.HTTP_201_CREATED)
        token = reg_res.data['token']

        # 2. Autoryzacja tokenem i podgląd profilu
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token}')
        me_res = self.client.get(self.me_url)
        self.assertEqual(me_res.status_code, status.HTTP_200_OK)
        self.assertEqual(me_res.data['username'], 'jan_student')

        # 3. Utworzenie przedmiotu
        sub_res = self.client.post(
            self.subjects_url,
            {'name': 'Bazy danych', 'color_hex': '#2563EB', 'semester': '2026/2027 Zima'},
            format='json',
        )
        self.assertEqual(sub_res.status_code, status.HTTP_201_CREATED)
        subject_id = sub_res.data['id']

        # 4. Utworzenie zadania + walidacja błędnych danych
        bad_task = self.client.post(
            self.tasks_url,
            {'title': 'Lab 4', 'estimated_minutes': 0},
            format='json',
        )
        self.assertEqual(bad_task.status_code, status.HTTP_400_BAD_REQUEST)

        task_res = self.client.post(
            self.tasks_url,
            {
                'subject': subject_id,
                'title': 'Sprawozdanie z laboratorium 4',
                'due_date': '2026-12-20T23:59:00Z',
                'priority': 'high',
                'status': 'todo',
                'estimated_minutes': 120,
            },
            format='json',
        )
        self.assertEqual(task_res.status_code, status.HTTP_201_CREATED)
        task_id = task_res.data['id']

        # 5. Zmiana statusu zadania i podsumowanie
        patch_res = self.client.patch(
            f'{self.tasks_url}{task_id}/',
            {'status': 'done'},
            format='json',
        )
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertIsNotNone(patch_res.data['completed_at'])

        summary_res = self.client.get(f'{self.tasks_url}summary/')
        self.assertEqual(summary_res.status_code, status.HTTP_200_OK)
        self.assertEqual(summary_res.data['completed'], 1)
        self.assertEqual(summary_res.data['completion_rate'], 100.0)