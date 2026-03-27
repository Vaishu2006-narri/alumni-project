from django.shortcuts import render, redirect
from .models import Alumni,Message
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

def home(request):
    return render(request, 'index.html')

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        year = request.POST.get('year')
        company = request.POST.get('company')
        image = request.FILES.get('image')
        status = request.POST.get('status')
        resume = request.FILES.get('resume')

        Alumni.objects.create(
            name=name,
            email=email,
            graduation_year=int(year),
            company=company,
            image=image,
            status=status,
            resume=resume,
            )

        return redirect('/')

    return render(request, 'register.html')

def login(request):
    if request.method == "POST":
        print("LOGIN CLICKED")   
        return redirect('/alumni/')   

    return render(request, 'login.html')

def alumni(request):
    query = request.GET.get('q')
    company = request.GET.get('company')
    status = request.GET.get('status')

    data = Alumni.objects.all()

    if query:
        data = data.filter(name__icontains=query)

    if company:
        data = data.filter(company__icontains=company)

    if status:
        data = data.filter(status=status)

    total_alumni = Alumni.objects.count()
    companies = Alumni.objects.values('company').distinct().count()
    total_messages = Message.objects.count()

    return render(request, 'alumni.html', {
        'data': data,
        'total_alumni': total_alumni,
        'companies': companies,
        'total_messages': total_messages
    })
    
def delete_alumni(request, id):
    alumni = get_object_or_404(Alumni, id=id)
    alumni.delete()
    return redirect('/alumni/')
def edit_alumni(request, id):
    alumni = Alumni.objects.get(id=id)

    if request.method == "POST":
        alumni.name = request.POST.get('name')
        alumni.email = request.POST.get('email')
        alumni.graduation_year = request.POST.get('year')
        alumni.company = request.POST.get('company')
        alumni.save()
        return redirect('/alumni/')

    return render(request, 'edit.html', {'alumni': alumni})
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/alumni/')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')
def profile(request, id):
    alumni = Alumni.objects.get(id=id)
    return render(request, 'profile.html', {'alumni': alumni})
def inbox(request):
    messages = Message.objects.all().order_by('-timestamp')

    chat_dict = {}

    for m in messages:
        person = m.receiver if m.sender == "You" else m.sender

        if person != "You" and person not in chat_dict:
            chat_dict[person] = m.content

    return render(request, 'inbox.html', {'chats': chat_dict})

    return render(request, 'inbox.html', {'people': people})
def chat(request, name):
    messages = Message.objects.filter(receiver=name) | Message.objects.filter(sender=name)

    if request.method == "POST":
        msg = request.POST.get('message')

        Message.objects.create(
            sender="You",
            receiver=name,
            content=msg
        )

    return render(request, 'chat.html', {'messages': messages, 'name': name}) 
def working(request):
    if request.method == "POST":
        company = request.POST.get('company')
        location = request.POST.get('location')
        package = request.POST.get('package')
        offer_letter = request.FILES.get('offer_letter')
        id_proof = request.FILES.get('id_proof')

        # save logic later (for now just test)

    return render(request, 'working.html')
