"""AI provider layer for ORATIO.

Default provider: local Ollama + Qwen3.  OpenAI remains available as an
optional fallback for users who already have an API key.
"""
import json
import os
import urllib.error
import urllib.request
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
load_dotenv(os.path.join(BASE_DIR, ".env"))

LANGUAGE_NAMES = {
    "English": "English",
    "Malayalam": "Malayalam",
    "Spanish": "Spanish",
}


def provider_name():
    """Return the configured provider: ollama or openai."""
    value = os.getenv("AI_PROVIDER", "ollama").strip().lower()
    return value if value in {"ollama", "openai"} else "ollama"


def ollama_url():
    return os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")


def ollama_model():
    # Qwen3 4B is a practical local default: about 2.5 GB in the Ollama
    # quantized build and designed for multilingual instruction following.
    return os.getenv("OLLAMA_MODEL", "qwen3:4b-instruct").strip() or "qwen3:4b-instruct"


def get_client():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key or key.lower() in {"your_key", "your-openai-api-key", "your-api-key"}:
        raise RuntimeError("OPENAI_API_KEY is not configured. Add it to .env and restart Django.")
    return OpenAI(api_key=key)


def model_name():
    return os.getenv("OPENAI_TEXT_MODEL", "gpt-5.6-luna").strip() or "gpt-5.6-luna"


def _ollama_chat(messages, *, system=None, json_mode=False):
    payload_messages = []
    if system:
        payload_messages.append({"role": "system", "content": system})
    payload_messages.extend(messages)

    payload = {
        "model": ollama_model(),
        "messages": payload_messages,
        "stream": False,
        "options": {"temperature": 0.3},
    }
    if json_mode:
        payload["format"] = "json"

    request = urllib.request.Request(
        f"{ollama_url()}/api/chat",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "ORATIO could not connect to Ollama. Make sure Ollama is installed, "
            f"running, and the model '{ollama_model()}' is available."
        ) from exc
    except (TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError("Ollama did not return a valid response. Please try again.") from exc

    content = ((data.get("message") or {}).get("content") or "").strip()
    if not content:
        raise RuntimeError("Ollama returned an empty response.")
    return content


def _text_response(messages, *, system=None, json_mode=False):
    if provider_name() == "openai":
        client = get_client()
        kwargs = {"model": model_name(), "input": messages}
        if system:
            kwargs["instructions"] = system
        response = client.responses.create(**kwargs)
        return (response.output_text or "").strip()
    return _ollama_chat(messages, system=system, json_mode=json_mode)


def _tutor_instructions(language):
    target = LANGUAGE_NAMES.get(language, language)
    return f"""You are ORATIO, an AI language-learning tutor.
The learner is studying {target}.
Help with conversation, grammar, vocabulary, pronunciation guidance, corrections, and examples.
Use the target language when useful, but explain clearly in simple language.
If the learner makes an error, give the corrected version and a short explanation.
For Malayalam, preserve Malayalam script and do not translate it unnecessarily.
Keep answers useful and reasonably concise.
Never claim to be human."""


def ask_ai(message, language="English", history=None):
    messages = []
    for item in (history or [])[-12:]:
        if item.get("role") in {"user", "assistant"} and item.get("content"):
            messages.append({"role": item["role"], "content": str(item["content"])})
    messages.append({"role": "user", "content": str(message)})
    answer = _text_response(messages, system=_tutor_instructions(language))
    return answer or "I could not generate a response."


def correct_text(text, language="English"):
    system = (
        f"You are an expert {language} language teacher. Correct learner writing. "
        "Return the corrected text first, followed by a short explanation and one natural example. "
        "For Malayalam, preserve Malayalam script."
    )
    answer = _text_response(
        [{"role": "user", "content": f"Correct this learner text:\n{text}"}],
        system=system,
    )
    return {"corrected": answer or text, "explanation": ""}


def evaluate_voice_answer(question, transcript, language):
    transcript = (transcript or "").strip()
    if not transcript:
        return {"score": 0, "mistake": "No speech was detected.", "corrected": ""}

    system = f"""You are an expert {language} language teacher evaluating a spoken answer.
Judge meaning, grammar and target-language accuracy. Do not punish minor transcription errors.
Return ONLY valid JSON with exactly these keys: score (integer 0-100), mistake (string), corrected (string).
"""
    prompt = (
        f"Question: {question.get('question', '')}\n"
        f"Expected answer: {question.get('expected', '')}\n"
        f"Learner transcript: {transcript}"
    )

    raw = _text_response(
        [{"role": "user", "content": prompt}],
        system=system,
        json_mode=True,
    )
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = {"score": 0, "mistake": raw, "corrected": transcript}

    try:
        score = int(data.get("score", 0))
    except (TypeError, ValueError):
        score = 0
    return {
        "score": max(0, min(100, score)),
        "mistake": str(data.get("mistake", "")),
        "corrected": str(data.get("corrected", transcript)),
    }
