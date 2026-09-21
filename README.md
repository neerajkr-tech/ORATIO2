# ORATIO — Django Language Learning Platform

ORATIO uses **Python + Django + HTML + Tailwind CSS**. The project is Django-based; templates use Django Template Language.

## Local open-source AI
- AI Tutor, sentence correction and voice-answer evaluation use a **local Ollama model by default**.
- The default model is **Qwen3 4B Instruct**, a multilingual open model available through Ollama.
- No OpenAI API key is required for the text AI features when `AI_PROVIDER=ollama`.
- OpenAI remains an optional provider for text AI, and the existing OpenAI transcription/TTS pipeline remains available for voice features.

## Current language features
- English, Malayalam and Spanish lessons
- 10 lessons available in each of the three languages
- Language-specific vocabulary and example sentences
- Vocabulary/example pronunciation with OpenAI TTS when configured, plus browser speech fallback
- Smart text quiz with language-specific answers
- Malayalam on-screen Unicode keyboard and Spanish special-character keyboard
- Voice quiz with browser microphone recording, audio-file fallback, transcription and AI evaluation
- Voice practice with Record/Stop, playback and language-specific target sentences
- AI tutor and sentence correction
- AI conversation history, quiz history and learner progress

## Run
1. Install **Ollama** on Windows from the official Ollama website.
2. Open PowerShell and download the local model:
   `ollama pull qwen3:4b-instruct`
3. Test it:
   `ollama run qwen3:4b-instruct`
4. Open PowerShell in the ORATIO project folder.
5. Create/activate a virtual environment.
6. Install dependencies:
   `python -m pip install -r requirements.txt`
7. Create `.env` in the project root by copying `.env.example`.
8. Leave `AI_PROVIDER=ollama` for the local open-source AI.
9. Start Django:
   `python manage.py runserver`
10. Open `http://127.0.0.1:8000/`

### What is local vs cloud?
- **Local Ollama/Qwen3:** AI Tutor, sentence correction and AI evaluation of a transcript.
- **OpenAI (optional):** browser-recorded audio transcription and TTS in the current voice pipeline.

If Ollama is not running, the AI Tutor will show a clear connection/configuration message instead of silently failing.

## URL format
All Django routes use trailing slashes consistently (for example `/login/`, `/register/`, and `/dashboard/`). Templates use Django `{% url %}` tags instead of hard-coded application paths, so navigation stays correct if routes change.

## Start locally
```powershell
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
```
Open `http://127.0.0.1:8000/login/`.

The project includes `frontend/static/.gitkeep` so the configured `STATICFILES_DIRS` directory exists from a fresh checkout.
