from django.shortcuts import render, get_object_or_404, redirect
from .models import clip as Clip, Language
from .forms import ClipForm, ContactForm
from django.contrib import messages


def clip_list(request):
    clips = Clip.objects.filter(approved=True)
 
    selected_language = request.GET.get('language')
    if selected_language:
        clips = clips.filter(language__id=selected_language)
        selected_language = int(selected_language)
 
    selected_category = request.GET.get('category')
    if selected_category:
        clips = clips.filter(category=selected_category)
 
    language_options = [
        {'id': lang.id, 'name': lang.name, 'is_selected': lang.id == selected_language}
        for lang in Language.objects.all()
    ]
    category_options = [
        {'value': value, 'label': label, 'is_selected': value == selected_category}
        for value, label in Clip.CATEGORY_CHOICES
    ]
 
    return render(request, 'archive/clip_list.html', {
        'clips': clips,
        'language_options': language_options,
        'category_options': category_options,
    })
    
def clip_detail(request, clip_id):
    clip = get_object_or_404(Clip, id=clip_id, approved=True)
    return render(request, 'archive/clip_detail.html', {'clip': clip})

 
def clip_upload(request):
    if request.method == 'POST':
        form = ClipForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Clip uploaded successfully!")
            return redirect('clip_list')
        else:
            messages.error(request, "Please fix the errors below and try again.")
    else:
        form = ClipForm()
    return render(request, 'archive/clip_upload.html', {'form': form})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent — we'll be in touch.")
            return redirect('clip_list')
        else:
            messages.error(request, "Please fix the errors below and try again.")
    else:
        form = ContactForm()
    return render(request, 'archive/contact.html', {'form': form})