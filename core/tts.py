from gtts import gTTS
import os
import uuid

class AudioGenerator:
    def __init__(self, output_dir: str = "temp_audio"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_audio(self, text: str, language: str = "English") -> str:
        """
        Generates an MP3 audio file from the provided text using gTTS.
        Returns the path to the generated file.
        """
        if not text or len(text.strip()) == 0:
            return None

        # Map language selection to gTTS language codes
        lang_code = "en"
        if language == "Hindi":
            lang_code = "hi"
            
        # Generate a unique filename to avoid conflicts
        filename = f"{uuid.uuid4().hex}.mp3"
        filepath = os.path.join(self.output_dir, filename)

        try:
            tts = gTTS(text=text, lang=lang_code, slow=False)
            tts.save(filepath)
            return filepath
        except Exception as e:
            print(f"Error generating audio: {e}")
            return None

    def cleanup(self):
        """
        Removes all generated audio files from the temporary directory.
        """
        if os.path.exists(self.output_dir):
            for file in os.listdir(self.output_dir):
                if file.endswith(".mp3"):
                    try:
                        os.remove(os.path.join(self.output_dir, file))
                    except:
                        pass
