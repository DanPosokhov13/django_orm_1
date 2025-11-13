from django.shortcuts import render, get_object_or_404
from books.models import Book

def books_view(request):
    template = 'books/books_list.html'
    books = Book.objects.all()
    context = {'books': books}
    return render(request, template, context)

def book_per_pub_date(request, pub_date):
    template = 'books/single_book.html'
    book = get_object_or_404(Book, pub_date=pub_date)

    previous_book = Book.objects.filter(
        pub_date__lt=book.pub_date
    ).order_by('-pub_date').first()
    
    next_book = Book.objects.filter(
        pub_date__gt=book.pub_date
    ).order_by('pub_date').first()
    
    context = {
        'book': book,
        'previous_book': previous_book,
        'next_book': next_book,
    }
    return render(request, template, context)