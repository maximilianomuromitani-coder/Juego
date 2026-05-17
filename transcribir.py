import speech_recognition as sr

mic = sr.Microphone()
recog = sr.Recognizer()

def speech():
    with mic as source:
        recog.adjust_for_ambient_noise(source)
        audio = recog.listen(source)

    try:
        return recog.recognizee_google(audio, language="es-CO")
    
    except:
        return 'No reconoci tu audio, intenta de nueva'
    
texto=speech()
print(texto)
