from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Category, LostItem
from found_items.models import FoundItem
from datetime import date
class CampusFindTests(TestCase):
    def setUp(self):
        self.cat = Category.objects.create(name='Electronics')
        self.data = dict(name='Calculator', category=self.cat, description='Black', location='Lab', date=date(2020,1,1), contact='demo@example.com')
        self.item = LostItem.objects.create(**self.data)
        FoundItem.objects.create(**{**self.data, 'name':'Scientific Calculator'})
    def test_matching(self):
        response = self.client.get(reverse('lost_items:detail', args=[self.item.pk]))
        self.assertContains(response, 'Scientific Calculator')
    def test_create(self):
        response = self.client.post(reverse('lost_items:add'), {**self.data, 'category':self.cat.pk, 'date':'2020-01-01', 'consent':'on'})
        self.assertEqual(response.status_code,302)
        self.assertEqual(LostItem.objects.count(),2)
    def test_staff_crud(self):
        url = reverse('lost_items:edit', args=[self.item.pk])
        self.assertEqual(self.client.get(url).status_code,302)
        self.client.force_login(get_user_model().objects.create_user(username='staff',is_staff=True))
        response = self.client.post(url,{**self.data,'category':self.cat.pk,'name':'Updated','date':'2020-01-01','consent':'on'})
        self.assertEqual(response.status_code,302)
        self.item.refresh_from_db()
        self.assertEqual(self.item.name,'Updated')
        self.client.post(reverse('lost_items:delete',args=[self.item.pk]))
        self.assertFalse(LostItem.objects.filter(pk=self.item.pk).exists())
