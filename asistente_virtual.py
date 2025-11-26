import pyttsx3
import speech_recognition as sr
import pywhatkit
import webbrowser
import datetime
import wikipedia
import yfinance as yf
import pyjokes

#engine = pyttsx3.init()
#for voz in engine.getProperty('voices'):
#    print(voz)

# Opciones de voz y de idioma
#id1 = 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-ES_HELENA_11.0'
#id2 = 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0'
#id3 = 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0'

# Escuchar nuestro microfono y devolver nuestro audio como texto
def transformar_audio_en_texto():

    # Almacenar recognizer en nuestra variable
    r = sr.Recognizer()

    # Configuarar el microfono
    with sr.Microphone() as origen:

        # Tiempo de espera
        r.pause_threshold = 0.8

        # Informar que comenzo la grabacion
        print("Ya puedes hablar")

        # grabar lo que escuche como audio
        audio = r.listen(origen)

        try:
            # Buscar el google
            pedido = r.recognize_google(audio, language='es-ES')

            # Prueba de que el pedido pudo ingresar
            print("Dijiste: " + pedido)

            # Devolver pedido
            return pedido

        # En el caso de que no comprenda el audio
        except sr.UnknownValueError:

            # Prueba de que no comprendio el audio
            print("Ups, no entendi")

            # Devolver error
            return "Sigo esperando"

        # En caso de que no pudo reslver el pedido
        except sr.RequestError:

            # Prueba de que no comprendio el audio
            print("Ups, no hay servicio")

            # Devolver error
            return "Sigo esperando"
        # En caso de errores inesperados

        except:

            # Prueba de que no comprendio el audio
            print("Ups, algo a salido mal")

            # Devolver error
            return "Sigo esperando"

# Funcion para que el asistenete pueda ser escuchado
def hablar(mensaje):

    # Encender el motor pyttsx3
    engine = pyttsx3.init()
    #engine.setProperty('voice', id1)

    # Pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

# Informar el dia de la semana
def pedir_dia():

    # Crear variables con datos de hoy
    dia = datetime.date.today()
    print(dia)

    # Crear variable para el dia de la semana
    dia_semana = dia.weekday()
    print(dia_semana)

    # Diccionario con nombre de los dias
    caledario = {0: 'Lunes',
            1: 'Martes',
            2: 'Miércoles',
            3: 'Jueves',
            4: 'Viernes',
            5: 'Sábado',
            6: 'Domingo'}

    # Decir e dia de a semana
    hablar(f'El dia es {caledario[dia_semana]}')

# Informar que hora es
def pedir_hora():

    #Crear una variable con datos de la hora
    hora = datetime.datetime.now()
    hora = f'En este momento son la {hora.hour} horas con {hora.minute} minutos y {hora.second} segundos'
    print(hora)

    # Decir la hora
    hablar(hora)

# Funcion saludo inicial
def saludo_inicial():

    #Crar variable con datos de hora
    hora = datetime.datetime.now()
    if hora.hour < 6 or hora.hour > 20:
        momento = 'Buenas noches'
    elif 6 <= hora.hour < 13:
        momento = 'Buen día'
    else:
        momento = 'Buenas tardes'

    # Decir el saludo
    hablar(f'{momento}, Bienvenido de nuevo, señor')

# Funcion central del asistente
def pedir_cosas():

    # Activar saludo inicial
    saludo_inicial()

    # Variable de corte
    comenzar = True

    # Loop central
    while comenzar:

        # Activar el micro y guardar el pedido en un String
        pedido = transformar_audio_en_texto().lower()

        if 'abrir youtube' in pedido:
            hablar('Con gusto, estoy abriendo Youtube')
            webbrowser.open('https://www.youtube.com')
            continue
        elif 'abrir navegador' in pedido:
            hablar('Claro, estoy en eso')
            webbrowser.open('https://www.google.com')
            continue
        elif 'que día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'que hora es' in pedido:
            pedir_hora()
            continue
        elif 'busca en wikipedia' in pedido:
            hablar('Buscando eso en wikipedia')
            pedido = pedido.replace('busca en wikipedia', '')
            wikipedia.set_lang('es')
            resultado = wikipedia.summary(pedido, sentences=1)
            hablar('Wikipedia dice lo siguiente')
            hablar(resultado)
            continue
        elif 'busca en Internet' in pedido:
            hablar('Ya mismo estoy en eso')
            pedido = pedido.replace('busca en Internet', '')
            pywhatkit.search(pedido)
            hablar('Esto he encontrado')
            continue
        elif 'reproducir' in pedido:
            hablar('Buena idea, ya comienzo a reproducirlo')
            pywhatkit.playonyt(pedido)
            continue
        elif 'broma' in pedido:
            hablar(pyjokes.get_joke('es'))
            continue
        elif 'precio de la acciones' in pedido:
            accion = pedido.split('de')[-1].strip()
            cartera = {'apple': 'APPL',
                       'amazon': 'AMZN',
                       'google': 'GOOGL',
            }
            try:
                accion_buscada = cartera[accion]
                accion_buscada = yf.Ticker(accion_buscada)
                precio_actual = accion_buscada.info['regularMarketPrice']
                hablar(f'La encontro, el precio de {accion} es {precio_actual}')
                continue
            except:
                hablar('Perdon no la he encontrado')
                continue
        elif 'adios' in pedido:
            hablar('Me voy a descansar, me avisar cualquier cosa')
            break

pedir_cosas()