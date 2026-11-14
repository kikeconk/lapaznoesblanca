import os
import random

from django.conf import settings
from django.shortcuts import render


def vista_mapas(request):
    """Página principal con la cartografía."""

    ruta_mapas = os.path.join(settings.BASE_DIR, "media", "mapas_jpg")
    lista_mapas = []

    tamaños_disponibles = [
        "mapa-grande",
        "mapa-mediano",
        "mapa-pequeno",
    ]

    if os.path.exists(ruta_mapas):
        for archivo in os.listdir(ruta_mapas):
            if archivo.lower().endswith((".jpg", ".jpeg", ".png")):
                nombre_limpio = os.path.splitext(archivo)[0].replace("_", " ")

                lista_mapas.append({
                    "archivo": archivo,
                    "municipio": nombre_limpio,
                    "departamento": "Colombia",
                    "ano": "2017",
                    "cantidad_victimas": "Registro Histórico",
                    "clase_tamaño": random.choice(tamaños_disponibles),
                })

        random.shuffle(lista_mapas)

    return render(request, "index.html", {
        "mapas": lista_mapas
    })


def literatura(request):
    """Página dedicada a autoras, libros y citas."""

    ruta_portadas = os.path.join(settings.BASE_DIR, "media", "portadas")

    def obtener_imagen(nombre_base):
        for extension in [".jpg", ".jpeg", ".png"]:
            archivo = nombre_base + extension

            if os.path.exists(os.path.join(ruta_portadas, archivo)):
                return f"portadas/{archivo}"

        return f"portadas/{nombre_base}.jpg"

    citas_autoras = [
        {
            "autora": "Han Kang",
            "libro": "Actos humanos",
            "anio": "2014",
            "frase": "El recuerdo es como una casa con las luces encendidas en medio de la noche oscura.",
            "imagen": obtener_imagen("actos_humanos"),
        },
        {
            "autora": "Han Kang",
            "libro": "La vegetariana",
            "anio": "2007",
            "frase": "Tuve un sueño.",
            "imagen": obtener_imagen("la_vegetariana"),
        },
        {
            "autora": "Hanan al-Shaykh",
            "libro": "La historia de Zahra",
            "anio": "1980",
            "frase": "La distancia entre mi madre y yo crece, se hace más profunda, aunque estuvimos tan unidas como una naranja y su ombligo.",
            "imagen": obtener_imagen("zahra"),
        },
        {
            "autora": "Shin Kyung-sook",
            "libro": "Por favor, cuida de mamá",
            "anio": "2008",
            "frase": "Para ti, mamá siempre fue mamá. Nunca se te ocurrió que alguna vez había sido una niña de tres, doce o veinte años.",
            "imagen": obtener_imagen("cuida_mama"),
        },
        {
            "autora": "Banana Yoshimoto",
            "libro": "Kitchen",
            "anio": "1988",
            "frase": "Los recuerdos verdaderamente felices siguen brillando. Con el tiempo, vuelven a la vida, uno tras otro.",
            "imagen": obtener_imagen("kitchen"),
        },
        {
            "autora": "Kiran Desai",
            "libro": "La herencia de la pérdida",
            "anio": "2006",
            "frase": "El presente cambia el pasado. Al mirar atrás, no encuentras lo que dejaste atrás.",
            "imagen": obtener_imagen("herencia_perdida"),
        },
        {
            "autora": "Arundhati Roy",
            "libro": "El dios de las pequeñas cosas",
            "anio": "1997",
            "frase": "Quizá sea cierto que las cosas pueden cambiar en un día.",
            "imagen": obtener_imagen("dios_pequenas_cosas"),
        },
        {
            "autora": "Elena Garro",
            "libro": "Los recuerdos del porvenir",
            "anio": "1963",
            "frase": "El porvenir era la repetición del pasado.",
            "imagen": obtener_imagen("recuerdos_porvenir"),
        },
    ]

    return render(request, "literatura.html", {
        "citas": citas_autoras
    })

def inicio(request):
    """Página principal del proyecto."""
    return render(request, "inicio.html")


def manifiesto(request):
    """Página que explica el significado de La paz no es blanca."""
    return render(request, "manifiesto.html")
