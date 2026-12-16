from django.http import HttpResponse
def saludo_principal(request):
 return HttpResponse("<h1>¡Hola, Bachillerato! Este es tu primer Django conWindows.</h1>")