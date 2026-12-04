from django.shortcuts import render
from .models import TextRecord


def text_list(request):
    texts = TextRecord.objects.order_by("-created_at")

    return render(request,"text_list.html",{"texts": texts}
    )