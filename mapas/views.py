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
    """Galería literaria de La paz no es blanca."""

    ruta_portadas = os.path.join(settings.BASE_DIR, "media", "portadas")

    def obtener_imagen(nombre_base):
        for extension in [".webp", ".jpg", ".jpeg", ".png"]:
            archivo = nombre_base + extension
            ruta = os.path.join(ruta_portadas, archivo)

            if os.path.exists(ruta):
                return f"portadas/{archivo}"

        return f"portadas/{nombre_base}.webp"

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
            "frase": "La distancia entre mi madre y yo crece, se hace más profunda.",
            "imagen": obtener_imagen("zahra"),
        },
        {
            "autora": "Shin Kyung-sook",
            "libro": "Por favor, cuida de mamá",
            "anio": "2008",
            "frase": "Nunca se te ocurrió que alguna vez había sido una niña.",
            "imagen": obtener_imagen("cuida_mama"),
        },
        {
            "autora": "Banana Yoshimoto",
            "libro": "Kitchen",
            "anio": "1988",
            "frase": "Los recuerdos felices siguen brillando con el paso del tiempo.",
            "imagen": obtener_imagen("kitchen"),
        },
        {
            "autora": "Kiran Desai",
            "libro": "La herencia de la pérdida",
            "anio": "2006",
            "frase": "El presente cambia la manera en que recordamos el pasado.",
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
        {
            "autora": "Jeanny Ivanna Chapeta",
            "libro": "Chipe",
            "anio": "",
            "frase": "Hay sabores que despiertan recuerdos que creíamos dormidos.",
            "imagen": obtener_imagen("chipe"),
        },
        {
            "autora": "Rosario Castellanos",
            "libro": "Balún Canán",
            "anio": "1957",
            "frase": "La memoria de un pueblo también habita en sus silencios.",
            "imagen": obtener_imagen("balun"),
        },
        {
            "autora": "Kazuo Ishiguro",
            "libro": "Nunca me abandones",
            "anio": "2005",
            "frase": "A veces comprendemos el amor cuando ya no podemos retenerlo.",
            "imagen": obtener_imagen("nunca_me_abandones"),
        },
        {
            "autora": "Frida Kahlo",
            "libro": "El diario de Frida Kahlo: un íntimo autorretrato",
            "anio": "",
            "frase": "Escribir también puede ser una forma de sobrevivir a uno mismo.",
            "imagen": obtener_imagen("alas_rotas"),
        },
        {
            "autora": "Sara Nović",
            "libro": "Girl at War",
            "anio": "2015",
            "frase": "La guerra termina en los mapas antes de terminar en quienes la vivieron.",
            "imagen": obtener_imagen("girl_at_war"),
        },
        {
            "autora": "Rosa Montero",
            "libro": "La ridícula idea de no volver a verte",
            "anio": "2013",
            "frase": "El duelo transforma la ausencia en una forma nueva de compañía.",
            "imagen": obtener_imagen("la_ridicula"),
        },
        {
            "autora": "Marvel Moreno",
            "libro": "En diciembre llegaban las brisas",
            "anio": "1987",
            "frase": "Hay vidas que aprenden demasiado pronto a esconder sus heridas.",
            "imagen": obtener_imagen("en_diciembre"),
        },
        {
            "autora": "Diamela Eltit",
            "libro": "Jamás el fuego nunca",
            "anio": "2007",
            "frase": "El cuerpo conserva las marcas de aquello que la historia intenta borrar.",
            "imagen": obtener_imagen("jamas_el_fuego"),
        },
        {
            "autora": "Marija Gimbutas",
            "libro": "The Language of the Goddess",
            "anio": "1989",
            "frase": "Los símbolos también guardan memoria de las culturas.",
            "imagen": obtener_imagen("the_language"),
        },
        {
            "autora": "Margaret Atwood",
            "libro": "El cuento de la criada",
            "anio": "1985",
            "frase": "Recordar puede convertirse en una forma de resistencia.",
            "imagen": obtener_imagen("la_criada"),
        },
        {
            "autora": "Anna Ajmátova",
            "libro": "Réquiem y otros escritos",
            "anio": "",
            "frase": "Hay dolores que una voz solitaria no puede nombrar.",
            "imagen": obtener_imagen("Ajmatova"),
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
