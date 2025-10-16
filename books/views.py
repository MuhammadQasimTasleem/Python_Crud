from django.views import generic
from django.urls import reverse_lazy
from .models import Book
from .forms import BookForm

class BookListView(generic.ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'
    paginate_by = 10  # optional

class BookDetailView(generic.DetailView):
    model = Book
    template_name = 'books/book_detail.html'

class BookCreateView(generic.CreateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'

class BookUpdateView(generic.UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'

class BookDeleteView(generic.DeleteView):
    model = Book
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('books:book_list')
