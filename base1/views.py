from django.shortcuts import render, get_object_or_404, redirect
from .models import Author


def author_list(request):
    authors = Author.objects.all()
    return render(request, "base1/author_list.html", {"authors": authors})


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    return render(request, "base1/author_detail.html", {"author": author})


def author_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        bio = request.POST.get("bio")
        age = request.POST.get("age")
        isman = request.POST.get("isman") == "on"
        sallery = request.POST.get("sallery")
        personalpage = request.POST.get("personalpage")
        portrait = request.FILES.get("portrait")

        Author.objects.create(
            name=name,
            email=email,
            bio=bio,
            age=age,
            isman=isman,
            sallery=sallery,
            personalpage=personalpage,
            portrait=portrait,
        )
        return redirect("author-list")

    return render(request, "base1/author_form.html", {"action": "Create"})


def author_update(request, pk):
    author = get_object_or_404(Author, pk=pk)

    if request.method == "POST":
        author.name = request.POST.get("name")
        author.email = request.POST.get("email")
        author.bio = request.POST.get("bio")
        author.age = request.POST.get("age")
        author.isman = request.POST.get("isman") == "on"
        author.sallery = request.POST.get("sallery")
        author.personalpage = request.POST.get("personalpage")
        if request.FILES.get("portrait"):
            author.portrait = request.FILES.get("portrait")
        author.save()
        return redirect("author-detail", pk=author.pk)

    return render(
        request, "base1/author_form.html", {"action": "Update", "author": author}
    )


def delete_author(request, pk):
    author = get_object_or_404(Author, pk=pk)
    if request.method == "POST":
        author.delete()
        return redirect("author-list")
    return render(request, "base1/author_confirm_delete.html", {"author": author})
