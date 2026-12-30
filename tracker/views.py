from django.shortcuts import render

# Create your views here.
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EntryForm
from .models import Entry


def entry_list(request):
    category = request.GET.get("category", "")
    qs = Entry.objects.order_by("-created_at")

    if category:
        qs = qs.filter(category=category)

    total = qs.aggregate(total=Sum("amount"))["total"] or 0

    return render(
        request,
        "tracker/list.html",
        {
            "entries": qs,
            "total": total,
            "selected_category": category,
            "categories": [c[0] for c in Entry.CATEGORY_CHOICES],
        },
    )


def entry_add(request):
    form = EntryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("entry_list")

    return render(request, "tracker/add.html", {"form": form})


def entry_delete(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if request.method == "POST":
        entry.delete()
    return redirect("entry_list")