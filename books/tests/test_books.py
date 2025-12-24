import pytest
from datetime import date
from books.models import Book
from django.urls import reverse
import json

@pytest.mark.django_db
class TestBookModel:
    def test_create_book(self):
        book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            isbn="1234567890123",
            published_date=date(2024, 1, 1),
            pages=300
        )
        assert book.title == "Test Book"
        assert book.author == "Test Author"
        assert book.isbn == "1234567890123"
        assert book.pages == 300
        assert Book.objects.count() == 1

    def test_book_str_method(self):
        book = Book.objects.create(
            title="Django Guide",
            author="John Doe",
            isbn="9876543210987",
            published_date=date(2023, 6, 15),
            pages=450
        )
        assert str(book) == "Django Guide"

    def test_book_ordering(self):
        book1 = Book.objects.create(
            title="First Book",
            author="Author A",
            isbn="1111111111111",
            published_date=date(2022, 1, 1),
            pages=200
        )
        book2 = Book.objects.create(
            title="Second Book",
            author="Author B",
            isbn="2222222222222",
            published_date=date(2023, 1, 1),
            pages=250
        )
        books = Book.objects.all()
        assert books[0] == book2
        assert books[1] == book1


@pytest.mark.django_db
class TestBookListView:
    def test_get_empty_book_list(self, client):
        response = client.get('/api/books/')
        assert response.status_code == 200
        data = response.json()
        assert data['books'] == []

    def test_get_book_list_with_books(self, client):
        Book.objects.create(
            title="Book 1",
            author="Author 1",
            isbn="1111111111111",
            published_date=date(2023, 1, 1),
            pages=200
        )
        Book.objects.create(
            title="Book 2",
            author="Author 2",
            isbn="2222222222222",
            published_date=date(2023, 2, 1),
            pages=300
        )
        response = client.get('/api/books/')
        assert response.status_code == 200
        data = response.json()
        assert len(data['books']) == 2

    def test_create_book_success(self, client):
        book_data = {
            'title': 'New Book',
            'author': 'New Author',
            'isbn': '1234567890123',
            'published_date': '2024-01-01',
            'pages': 350
        }
        response = client.post(
            '/api/books/',
            data=json.dumps(book_data),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = response.json()
        assert data['title'] == 'New Book'
        assert data['author'] == 'New Author'
        assert Book.objects.count() == 1

    def test_create_book_missing_field(self, client):
        book_data = {
            'title': 'Incomplete Book',
            'author': 'Some Author'
        }
        response = client.post(
            '/api/books/',
            data=json.dumps(book_data),
            content_type='application/json'
        )
        assert response.status_code == 400

    def test_create_book_invalid_json(self, client):
        response = client.post(
            '/api/books/',
            data='invalid json',
            content_type='application/json'
        )
        assert response.status_code == 400


@pytest.mark.django_db
class TestBookDetailView:
    def test_get_book_detail(self, client):
        book = Book.objects.create(
            title="Detail Book",
            author="Detail Author",
            isbn="9999999999999",
            published_date=date(2023, 5, 10),
            pages=400
        )
        response = client.get(f'/api/books/{book.id}/')
        assert response.status_code == 200
        data = response.json()
        assert data['title'] == 'Detail Book'
        assert data['author'] == 'Detail Author'

    def test_get_book_not_found(self, client):
        response = client.get('/api/books/999/')
        assert response.status_code == 404
        data = response.json()
        assert 'error' in data

    def test_update_book_success(self, client):
        book = Book.objects.create(
            title="Old Title",
            author="Old Author",
            isbn="1111111111111",
            published_date=date(2023, 1, 1),
            pages=200
        )
        update_data = {
            'title': 'Updated Title',
            'author': 'Updated Author',
            'pages': 250
        }
        response = client.put(
            f'/api/books/{book.id}/',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        assert response.status_code == 200
        book.refresh_from_db()
        assert book.title == 'Updated Title'
        assert book.author == 'Updated Author'
        assert book.pages == 250

    def test_update_book_not_found(self, client):
        update_data = {'title': 'New Title'}
        response = client.put(
            '/api/books/999/',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        assert response.status_code == 404

    def test_update_book_invalid_json(self, client):
        book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            isbn="1234567890123",
            published_date=date(2023, 1, 1),
            pages=200
        )
        response = client.put(
            f'/api/books/{book.id}/',
            data='invalid json',
            content_type='application/json'
        )
        assert response.status_code == 400

    def test_delete_book_success(self, client):
        book = Book.objects.create(
            title="Delete Book",
            author="Delete Author",
            isbn="5555555555555",
            published_date=date(2023, 3, 1),
            pages=150
        )
        book_id = book.id
        response = client.delete(f'/api/books/{book_id}/')
        assert response.status_code == 204
        assert Book.objects.filter(id=book_id).count() == 0

    def test_delete_book_not_found(self, client):
        response = client.delete('/api/books/999/')
        assert response.status_code == 404
