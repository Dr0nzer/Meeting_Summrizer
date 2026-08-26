import os
import warnings
import numpy as np
import soundcard as sc
from scipy.io.wavfile import write as write_wav
from faster_whisper import WhisperModel
from google import genai
from fpdf import FPDF

# Suppress ALL warnings so your terminal looks clean and professional
warnings.filterwarnings("ignore")

# ==========================================
# CONFIGURATION
# ==========================================
# Replace this with your actual Google AI Studio API Key
YOUR_API_KEY = os.environ.get("GEMINI_API_KEY")

AUDIO_FILENAME = "temp_meeting_audio.wav"
PDF_FILENAME = "Meeting_Summary.pdf"
SAMPLE_RATE = 16000

def record_audio():
    """Captures internal system audio directly (works with earphones)."""
    print("\n[INFO] RECORDING LIVE. Capturing meeting audio from system output...")
    print("[INFO] Press Ctrl+C in this terminal when the meeting ends.\n")
    
    recorded_frames = []
    
    speaker = sc.default_speaker()
    loopback_mic = sc.get_microphone(id=str(speaker.name), include_loopback=True)
    
    try:
        with loopback_mic.recorder(samplerate=SAMPLE_RATE, channels=1, blocksize=4096) as recorder:
            while True:
                data = recorder.record(numframes=4096)
                recorded_frames.append(data)
    except KeyboardInterrupt:
        print("\n[INFO] Recording stopped! Saving audio...")
        
    if recorded_frames:
        audio_data = np.concatenate(recorded_frames, axis=0)
        audio_data = np.int16(audio_data * 32767)
        write_wav(AUDIO_FILENAME, SAMPLE_RATE, audio_data)
        print("[INFO] Audio saved successfully.")
    else:
        print("[WARNING] No audio captured.")

def transcribe_audio():
    """Converts recorded audio to text via local Whisper."""
    print("🧠 Transcribing audio locally (this may take a moment depending on length)...")
    model = WhisperModel("base", device="cpu", compute_type="int8")
    
    segments, _ = model.transcribe(AUDIO_FILENAME, beam_size=5)
    
    full_transcript = ""
    for segment in segments:
        full_transcript += segment.text + " "
        
    return full_transcript

def summarize_and_create_pdf(transcript):
    """Summarizes text using Gemini API and outputs to PDF."""
    print("🤖 Sending transcript to Gemini to generate the executive summary...")
    
    client = genai.Client(api_key=YOUR_API_KEY)
    
    prompt = f"""
    You are an expert executive assistant. Read this raw meeting transcript and summarize it.
    Provide:
    1. A short executive summary.
    2. Key Takeaways.
    3. Action Items.
    
    Transcript:
    {transcript}
    """
    
    # UPDATED TO THE CORRECT MODEL VERSION
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
    )
    
    summary_text = response.text
    
    print("📄 Creating PDF...")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    for line in summary_text.split('\n'):
        clean_line = line.replace('**', '').replace('*', '-') 
        pdf.multi_cell(0, 10, txt=clean_line.encode('latin-1', 'replace').decode('latin-1'))
        
    pdf.output(PDF_FILENAME)
    print(f"✅ Success! Your summary is saved as {PDF_FILENAME}")

if __name__ == "__main__":
    record_audio()
    
    if os.path.exists(AUDIO_FILENAME):
        transcript = transcribe_audio()
        
        if transcript.strip():
            summarize_and_create_pdf(transcript)
        else:
            print("⚠️ No speech was detected to summarize.")
        
        os.remove(AUDIO_FILENAME)
