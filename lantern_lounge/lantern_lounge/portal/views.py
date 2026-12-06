from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def events(request):
    # Sample data so the Events page has unique content of its own
    upcoming = [
        {'date': 'Jan 16', 'name': 'Open Mic Evening', 'time': '7:00 PM', 'room': 'Main Hall'},
        {'date': 'Jan 23', 'name': 'Board Game Night', 'time': '6:30 PM', 'room': 'Garden Room'},
        {'date': 'Jan 30', 'name': 'Members\u2019 Potluck', 'time': '6:00 PM', 'room': 'Terrace'},
    ]
    return render(request, 'events.html', {'upcoming': upcoming})


def contact(request):
    sent = False
    name = ''
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        sent = True
    return render(request, 'contact.html', {'sent': sent, 'name': name})
