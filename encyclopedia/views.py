import re
from django.shortcuts import render, redirect, HttpResponse
from django.utils.autoreload import DJANGO_AUTORELOAD_ENV
from markdown2 import Markdown
from encyclopedia import util
import random

def md_to_html(title):
    con = util.get_entry(title)
    markdowner = Markdown()
    if con == None:
        return None
    else:
        return markdowner.convert(con)

def index(request):
    entries = util.list_entries()
    return render(request, "encyclopedia/index.html", {
        "entries": entries
    })

def entry(request, title):
    html_con = md_to_html(title)
    if html_con == None:
        return render(request, "encyclopedia/error.html")
    else:
        return render(request, "encyclopedia/entry.html",{'title': title,'content': html_con})

def new_page(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        if title in util.list_entries():
            return render(request, "encyclopedia/new_page.html", {
                "message": f"The entry '{title}' already exists. Please choose a different title."
            })
        else:
            util.save_entry(title, content)
            return redirect("entry", title=title)

    return render(request, "encyclopedia/new_page.html")

def editing(request,title):
    if request.method == "POST":
        content = request.POST['content']
        with open(f"entries/{title}.md", "w", encoding="utf-8") as file:
            file.write(content)
        return redirect("entry", title=title)
        #return HttpResponse(f"edit on {title} is done")

    entries = util.list_entries()
    if title in entries:
        with open(f"entries/{title}.md", "r", encoding="utf-8") as file:
            content = file.read()
        return render(request, "encyclopedia/edit.html",{"title":title, "content":content})
    else:
        return HttpResponse("Entry not found", status=404)

def rand(request):
    entries = util.list_entries()
    a = random.choice(entries)
    html_con = md_to_html(a)
    return render(request, "encyclopedia/entry.html",{'title': a,'content': html_con})

def search(request):
    a = request.GET["q"].strip()
    entries = util.list_entries()
    if not a:
        # If search box is empty → just show all entries
        return render(request, "encyclopedia/search.html", {"query": a,"results": entries})
    for i in entries:
        if i.lower() == a.lower():
            return redirect("entry", title=i)
    results = []
    for j in entries:
        if a.lower() in j.lower():
            results.append(j)
    return render(request, "encyclopedia/search.html", {"query": a,"results":results})

