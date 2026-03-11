from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Mensaje

def enviar_mensaje(request):
    usuarios = User.objects.all()

    if request.method == "POST":
        destinatario_id = request.POST.get("destinatario")
        contenido = request.POST.get("contenido")

        destinatario = User.objects.get(id=destinatario_id)

        Mensaje.objects.create(
            remitente=request.user,
            destinatario=destinatario,
            contenido=contenido
        )

        return redirect("home")

    return render(request, "mensajeria/enviar_mensaje.html", {"usuarios": usuarios})
