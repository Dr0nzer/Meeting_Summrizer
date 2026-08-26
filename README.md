# Meeting Summarizer AI 🎙️

An automated pipeline that captures system audio during live meetings, transcribes the speech locally using a high-efficiency Whisper model, and generates structured executive summaries and PDF reports using the Gemini API.

---

## ⚡ Features

* **Direct Loopback Audio Capture:** Records internal system output via WASAPI loopback, allowing full recording functionality even when using wired or wireless earphones.
* **Local Offline Transcription:** Employs `faster-whisper` (`base` model, INT8 quantization) for fast, lightweight local speech-to-text inference without cloud latency.
* **Intelligent Summarization:** Utilizes `gemini-3.6-flash` to extract an Executive Summary, Key Discussion Points, and Action Items.
* **Automated PDF Export:** Generates clean, formatted PDF reports ready for distribution.

---

## 🛠️ Architecture
[System Audio Stream] ──(WASAPI Loopback)──> [WAV Buffer]
│
[PDF Document] <──(FPDF)── [Gemini API] <──(Text)── [faster-whisper]


---


## 🚀 Quick Start

### 1. Prerequisites
Ensure you have **Python 3.10+** installed.

### 2. Clone Repository & Install Dependencies
```bash
git clone [https://github.com/](https://github.com/)<your-username>/meeting-summarizer.git
cd meeting-summarizer
pip install -r requirements.txt

API Key Configuration
Obtain an API key from Google AI Studio.

Set the key in your terminal session:

Command Prompt:

DOS
set GEMINI_API_KEY=your_api_key_here
PowerShell:

PowerShell
$env:GEMINI_API_KEY="your_api_key_here"
(Alternatively, assign the string directly to YOUR_API_KEY in summarizer.py for local testing).

4. Usage
Bash
python summarizer.py
Press Ctrl+C in the terminal when your meeting ends to finalize audio capture and generate Meeting_Summary.pdf.

📦 Dependencies
soundcard – WASAPI audio capture

faster-whisper – Local speech-to-text inference

google-genai – Google GenAI SDK

fpdf – PDF creation

numpy & scipy – Audio array and WAV file handling
