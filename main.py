# importation des packages
import pyttsx3
import PyPDF2

# Initialisation
droid = pyttsx3.init()
droid.setProperty('rate', 150)
droid.setProperty('volume', 1.0)

# Messages de bienvenue
droid.say("Bonjour Augustin, je commence la lecture")
droid.runAndWait()

# Lecture du PDF
with open('Programmer.pdf', 'rb') as livre:
    lecture = PyPDF2.PdfReader(livre)
    nombre_pages = len(lecture.pages)
    
    print(f" {nombre_pages} pages")
    droid.say(f"Le livre contient {nombre_pages} pages")
    droid.runAndWait()
    
    # Lecture de toutes les pages
    for num in range(nombre_pages):
        print(f"Page {num + 1}/{nombre_pages}")
        
        texte = lecture.pages[num].extract_text()
        
        if texte.strip():
            droid.say(f"Page {num + 1}")
            droid.say(texte)
            droid.runAndWait()

    droid.say("Lecture terminée")
    droid.runAndWait()

print("Terminé!")