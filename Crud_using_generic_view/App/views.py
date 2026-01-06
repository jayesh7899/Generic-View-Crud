from django.shortcuts import render

from .models import Student
from django.views.generic import ListView, DeleteView, DetailView, UpdateView, CreateView

# Create your views here.

class StudentCreateView(CreateView):
    model=Student
    fields=['name','email','roll']
    success_url='/stud/'


#list view

class StudentListView(ListView):
    model=Student
    context_object_name='students'


#Detail view


class StudentDetailView(DetailView):
    model=Student
    context_object_name='student'


# update views here.

class StudentUpdateView(UpdateView):
    model=Student
    fields=['name','email','roll']
    success_url='/stud/'

# delete views here.
class StudentDeleteView(DeleteView):
    model=Student
    success_url='/stud/'