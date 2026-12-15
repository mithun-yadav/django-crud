from rest_framework.test import APITestCase
from .models import Task

class TaskAPITests(APITestCase):
    def test_crud(self):
        r = self.client.post('/api/tasks/', {'title': 'A'}, format='json')
        self.assertEqual(r.status_code, 201)
        pk = r.data['id']
        self.assertEqual(self.client.get(f'/api/tasks/{pk}/').data['title'], 'A')
        r = self.client.patch(f'/api/tasks/{pk}/', {'completed': True}, format='json')
        self.assertTrue(r.data['completed'])
        self.assertEqual(self.client.delete(f'/api/tasks/{pk}/').status_code, 204)
        self.assertEqual(Task.objects.count(), 0)

    def test_filter_and_validation(self):
        Task.objects.create(title='x', completed=True)
        Task.objects.create(title='y')
        r = self.client.get('/api/tasks/?completed=true')
        self.assertEqual(r.data['count'], 1)
        self.assertEqual(self.client.post('/api/tasks/', {}, format='json').status_code, 400)
