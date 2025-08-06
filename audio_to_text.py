import speech_recognition as sr

# Load the recognizer
recognizer = sr.Recognizer()

# Load the audio file
audio_file = "data\harvard.wav"
with sr.AudioFile(audio_file) as source:
    audio_data = recognizer.record(source)
    text = recognizer.recognize_google(audio_data)

print(text)
