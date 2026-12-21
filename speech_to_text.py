import speech_recognition as sr
import os

def transcribe_audio(audio_file_path):
    """
    Transcribe audio file to text
    
    Args:
        audio_file_path: Path to the audio file (WAV format recommended)
    
    Returns:
        Transcribed text or error message
    """
    recognizer = sr.Recognizer()
    
    try:
        # Load audio file
        with sr.AudioFile(audio_file_path) as source:
            print("Loading audio file...")
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            # Record the audio data
            audio_data = recognizer.record(source)
            print("Transcribing...")
            
        # Recognize speech using Google Speech Recognition
        text = recognizer.recognize_google(audio_data)
        return text
        
    except sr.UnknownValueError:
        return "Error: Could not understand the audio"
    except sr.RequestError as e:
        return f"Error: Could not request results; {e}"
    except FileNotFoundError:
        return "Error: Audio file not found"
    except Exception as e:
        return f"Error: {str(e)}"

def transcribe_microphone():
    """
    Transcribe speech from microphone in real-time
    
    Returns:
        Transcribed text or error message
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise... Please wait.")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Listening... Speak now!")
            # Listen for audio input
            audio_data = recognizer.listen(source, timeout=5)
            print("Transcribing...")
            
        # Recognize speech
        text = recognizer.recognize_google(audio_data)
        return text
        
    except sr.WaitTimeoutError:
        return "Error: No speech detected within timeout period"
    except sr.UnknownValueError:
        return "Error: Could not understand the audio"
    except sr.RequestError as e:
        return f"Error: Could not request results; {e}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    """Main function to run the speech-to-text tool"""
    print("=" * 50)
    print("Speech-to-Text Transcription Tool")
    print("=" * 50)
    print("\nChoose an option:")
    print("1. Transcribe from audio file")
    print("2. Transcribe from microphone")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ")
    
    if choice == "1":
        file_path = input("Enter the path to your audio file: ")
        print("\n" + "-" * 50)
        result = transcribe_audio(file_path)
        print("Transcription Result:")
        print(result)
        print("-" * 50)
        
    elif choice == "2":
        print("\n" + "-" * 50)
        result = transcribe_microphone()
        print("Transcription Result:")
        print(result)
        print("-" * 50)
        
    elif choice == "3":
        print("Exiting... Goodbye!")
        return
    else:
        print("Invalid choice. Please run the program again.")

if __name__ == "__main__":
    main()