import speech_recognition as sr
from pydub import AudioSegment


def voice_to_text(audio_file):

    try:

        print("VOICE PROCESSING STARTED")

        wav_file = "voice_message.wav"

        audio = AudioSegment.from_file(audio_file)

        audio.export(wav_file, format="wav")

        recognizer = sr.Recognizer()

        with sr.AudioFile(wav_file) as source:

            audio_data = recognizer.record(source)

            text = recognizer.recognize_google(audio_data)

            print("VOICE TEXT:", text)

            return text.lower()

    except Exception as e:

        print("VOICE ERROR:", e)

        return "create a modern gym website"