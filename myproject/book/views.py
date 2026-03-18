from django.shortcuts import render
from django.http import HttpResponse
from .models import Book

# Create your views here.
def home(request):
    return render(request, "homepage.html")

def addrecordpage(request):
    return render(request, "addrecord.html")

def addrecorddb(request):
    bn = request.GET.get("bname")
    an = request.GET.get("aname")
    ry = request.GET.get("ryear")
    coun = request.GET.get("country")
    b = Book(book_name=bn, author_name=an, released_year=ry, country=coun)
    s = Book.objects.filter(book_name=bn, author_name=an, released_year=ry, country=coun)

    if s.exists():
        return HttpResponse("Book Already Exists")
    else:
        b.save()
        return HttpResponse("Book Added")
    
def displayrecorddb(request):
    s = Book.objects.all().values()
    mycontext = {'myrecords':s,}
    return render(request, "displayrecord.html", mycontext)

def deleterecordpage(request):
    return render(request, "deleterecord.html")

def deleterecorddb(request):
    bn = request.GET.get("bname")
    an = request.GET.get("aname")
    s = Book.objects.filter(book_name=bn, author_name=an)
    if s.exists():
        s.delete()
        return HttpResponse("Book Deleted Successfully")
    else:
        return HttpResponse("Book Not Found")

def updaterecordpage(request):
    return render(request, "updaterecord.html")

def updaterecorddb(request):
    bn = request.GET.get("bname")
    nbn = request.GET.get("nbname")
    nan = request.GET.get("naname")
    nry = request.GET.get("nryear")
    ncoun = request.GET.get("ncountry")
    s = Book.objects.filter(book_name=bn)

    if s.exists():
        s.update(book_name=nbn, author_name=nan, released_year=nry, country=ncoun)
        return HttpResponse("Book Updated successfully")
    else:
        return HttpResponse("Book Not Found Cannot Update")

def searchrecordpage(request):
    return render(request, "searchrecord.html")

def searchrecorddb(request):
    bn = request.GET.get("bname")
    s = Book.objects.filter(book_name=bn)

    if s.exists():
        mycontext = {'myrecords':s,}
        return render(request, "searchedrecords.html", mycontext)
    else:
        return HttpResponse("Book Not Found")
