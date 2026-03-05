from django.shortcuts import render

# Create your views here.
def index(request):
    title = "Главная страница"
    description = "Добро пожаловать!"
    return render(request, 'index.html', locals())

def contacts(request):
    title = "Контакты"
    description = "Свяжитесь с нами"
    phone = "+996 555 555 555"
    address = "г. Ош"
    return render(request, 'contacts.html', locals())

