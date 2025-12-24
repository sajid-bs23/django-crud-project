from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Book
import json
from datetime import datetime

@csrf_exempt
@require_http_methods(["GET", "POST"])
def book_list(request):
    if request.method == 'GET':
        books = Book.objects.all()
        data = [{
            'id': book.id,
            'title': book.title,
            'author': book.author,
            'isbn': book.isbn,
            'published_date': book.published_date.isoformat(),
            'pages': book.pages
        } for book in books]
        return JsonResponse({'books': data}, status=200)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            book = Book.objects.create(
                title=data['title'],
                author=data['author'],
                isbn=data['isbn'],
                published_date=datetime.strptime(data['published_date'], '%Y-%m-%d').date(),
                pages=data['pages']
            )
            return JsonResponse({
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'isbn': book.isbn,
                'published_date': book.published_date.isoformat(),
                'pages': book.pages
            }, status=201)
        except (KeyError, ValueError, json.JSONDecodeError) as e:
            return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def book_detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return JsonResponse({'error': 'Book not found'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse({
            'id': book.id,
            'title': book.title,
            'author': book.author,
            'isbn': book.isbn,
            'published_date': book.published_date.isoformat(),
            'pages': book.pages
        }, status=200)
    
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            book.title = data.get('title', book.title)
            book.author = data.get('author', book.author)
            book.isbn = data.get('isbn', book.isbn)
            if 'published_date' in data:
                book.published_date = datetime.strptime(data['published_date'], '%Y-%m-%d').date()
            book.pages = data.get('pages', book.pages)
            book.save()
            return JsonResponse({
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'isbn': book.isbn,
                'published_date': book.published_date.isoformat(),
                'pages': book.pages
            }, status=200)
        except (ValueError, json.JSONDecodeError) as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    elif request.method == 'DELETE':
        book.delete()
        return JsonResponse({'message': 'Book deleted successfully'}, status=204)
