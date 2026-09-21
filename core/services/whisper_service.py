import io
import os
from openai import OpenAI

LANGUAGE_CODES = {
    'English': 'en',
    'Malayalam': 'ml',
    'Spanish': 'es',
}


def _client():
    key = os.getenv('OPENAI_API_KEY', '')
    return OpenAI(api_key=key) if key else None


def transcribe_audio(uploaded_file, language='English'):
    client = _client()
    if client is None:
        raise RuntimeError('OPENAI_API_KEY is not configured.')

    data = uploaded_file.read()
    if not data:
        return ''

    filename = getattr(uploaded_file, 'name', 'answer.webm') or 'answer.webm'
    content_type = getattr(uploaded_file, 'content_type', None) or 'audio/webm'
    file_obj = io.BytesIO(data)
    file_obj.name = filename

    kwargs = {
        'model': os.getenv('OPENAI_TRANSCRIBE_MODEL', 'gpt-4o-mini-transcribe'),
        'file': (filename, file_obj, content_type),
    }
    code = LANGUAGE_CODES.get(language)
    if code:
        kwargs['language'] = code

    result = client.audio.transcriptions.create(**kwargs)
    return (getattr(result, 'text', '') or '').strip()
