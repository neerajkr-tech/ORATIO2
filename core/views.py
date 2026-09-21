import json
import os
import tempfile
from pathlib import Path

from django.http import JsonResponse, HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from django.conf import settings

from backend.database import get_db, init_database, get_completed_lessons
from core.services.lesson_service import get_all_lessons, get_lesson_by_id
from core.services.quiz_service import get_quiz, calculate_result, save_attempt
from core.services.whisper_service import transcribe_audio
from core.services.ai_service import ask_ai, correct_text, evaluate_voice_answer

ALLOWED_LANGUAGES = ['English', 'Malayalam', 'Spanish']
TOTAL_LESSONS = 0

LANGUAGE_CODES = {'English': 'en', 'Malayalam': 'ml', 'Spanish': 'es'}

# Built-in virtual keyboards. These do not depend on Windows/browser language settings.
KEYBOARD_LAYOUTS = {
    'English': [
        list('qwertyuiop'),
        list('asdfghjkl'),
        list('zxcvbnm'),
    ],
    'Spanish': [
        list('qwertyuiop'),
        list('asdfghjklñ'),
        list('zxcvbnm'),
        ['á', 'é', 'í', 'ó', 'ú', 'ü', '¿', '¡'],
    ],
    'Malayalam': [
        list('൧൨൩൪൫൬൭൮൯'),
        list('അആഇഈഉഊഋഎഏഐഒഓഔ'),
        list('കഖഗഘങചഛജഝഞ'),
        list('ടഠഡഢണതഥദധന'),
        list('പഫബഭമയരലവശഷസഹ'),
        list('ളഴറ'),
        ['ാ', 'ി', 'ീ', 'ു', 'ൂ', 'ൃ', 'െ', 'േ', 'ൈ', 'ൊ', 'ോ', 'ൌ', 'ം', 'ഃ', '്'],
    ],
}


def ensure_db():
    init_database()


def logged_in(request):
    return bool(request.session.get('user_id'))


def require_login(request):
    if not logged_in(request):
        return redirect('login')
    return None


def user_row(user_id):
    db = get_db()
    row = db.execute('SELECT * FROM users WHERE id=?', (user_id,)).fetchone()
    db.close()
    return row


def home(request):
    return render(request, 'index.html')


@require_http_methods(['GET', 'POST'])
def register(request):
    ensure_db()
    error = None
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm = request.POST.get('confirm_password', '')
        language = request.POST.get('language', 'English')

        if not fullname or not email or not password:
            error = 'Please fill in all required fields.'
        elif password != confirm:
            error = 'Passwords do not match.'
        elif len(password) < 6:
            error = 'Password must contain at least 6 characters.'
        else:
            if language not in ALLOWED_LANGUAGES:
                language = 'English'
            from werkzeug.security import generate_password_hash
            db = get_db()
            exists = db.execute('SELECT id FROM users WHERE email=?', (email,)).fetchone()
            if exists:
                error = 'An account with this email already exists.'
                db.close()
            else:
                db.execute('''INSERT INTO users (fullname,email,password,language,level,lessons_completed,quiz_score,quiz_attempts,best_quiz_score) VALUES (?,?,?,?,?,?,?,?,?)''', (fullname, email, generate_password_hash(password), language, 'Not Tested', 0, 0, 0, 0))
                db.commit()
                db.close()
                return redirect('login')
    return render(request, 'register.html', {'error': error})


@require_http_methods(['GET', 'POST'])
def login(request):
    ensure_db()
    error = None
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE email=?', (email,)).fetchone()
        db.close()
        if user:
            from werkzeug.security import check_password_hash
            try:
                valid = check_password_hash(user['password'], password)
            except Exception:
                valid = False
        else:
            valid = False
        if valid:
            request.session['user_id'] = user['id']
            request.session['fullname'] = user['fullname']
            request.session['email'] = user['email']
            request.session['language'] = user['language'] or 'English'
            return redirect('dashboard')
        error = 'Invalid email or password.'
    return render(request, 'login.html', {'error': error})


def logout(request):
    request.session.flush()
    return redirect('login')


def dashboard(request):
    guard = require_login(request)
    if guard: return guard
    uid = request.session['user_id']
    language = request.session.get('language', 'English')
    user = user_row(uid)
    if not user:
        request.session.flush()
        return redirect('login')
    completed = get_completed_lessons(uid, language)
    db = get_db()
    latest = db.execute('SELECT * FROM quiz_attempts WHERE user_id=? AND language=? ORDER BY id DESC LIMIT 1', (uid, language)).fetchone()
    history = db.execute('SELECT * FROM quiz_attempts WHERE user_id=? AND language=? ORDER BY id DESC LIMIT 10', (uid, language)).fetchall()
    db.close()
    lesson_total = max(len(get_all_lessons(language)), 1)
    lesson_percentage = round(len(completed) / lesson_total * 100, 1)
    quiz_percentage = float(latest['score']) if latest else 0
    overall = round((lesson_percentage + quiz_percentage) / 2, 1)
    return render(request, 'dashboard.html', {
        'user': user, 'fullname': user['fullname'], 'language': language,
        'completed_lessons': len(completed), 'lesson_percentage': lesson_percentage,
        'quiz_percentage': quiz_percentage, 'overall_percentage': overall,
        'latest_quiz': latest, 'quiz_history': history,
    })


def language(request):
    guard = require_login(request)
    if guard: return guard
    return render(request, 'language.html', {'current_language': request.session.get('language', 'English')})


def select_language(request, language):
    guard = require_login(request)
    if guard: return guard
    if language not in ALLOWED_LANGUAGES:
        return redirect('language')
    db = get_db()
    db.execute('UPDATE users SET language=? WHERE id=?', (language, request.session['user_id']))
    db.commit(); db.close()
    request.session['language'] = language
    return redirect('language_dashboard', language=language)


def language_dashboard(request, language):
    guard = require_login(request)
    if guard: return guard
    if language not in ALLOWED_LANGUAGES:
        return redirect('language')
    request.session['language'] = language
    return render(request, 'language_dashboard.html', {'language': language})


def lessons(request):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    return render(request, 'lessons.html', {'lessons': get_all_lessons(language), 'language': language})


def lessons_language(request, language):
    guard = require_login(request)
    if guard: return guard
    if language not in ALLOWED_LANGUAGES:
        return redirect('language')
    request.session['language'] = language
    return render(request, 'lessons.html', {'lessons': get_all_lessons(language), 'language': language})


def lesson_detail(request, lesson_id):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    lesson = get_lesson_by_id(lesson_id, language)
    if not lesson:
        return redirect('lessons_language', language=language)
    return render(request, 'lesson_detail.html', {'lesson': lesson, 'language': language, 'language_code': LANGUAGE_CODES.get(language, 'en')})


@require_http_methods(['POST'])
def complete_lesson(request):
    guard = require_login(request)
    if guard: return guard
    lesson_id = request.POST.get('lesson_id')
    if not lesson_id:
        return JsonResponse({'success': False, 'message': 'Lesson ID required'}, status=400)
    language = request.session.get('language', 'English')
    db = get_db()
    db.execute('''INSERT INTO lesson_progress (user_id,lesson_id,language,completed) VALUES (?,?,?,1) ON CONFLICT(user_id,lesson_id,language) DO UPDATE SET completed=1, completed_at=CURRENT_TIMESTAMP''', (request.session['user_id'], int(lesson_id), language))
    count = db.execute('SELECT COUNT(*) AS c FROM lesson_progress WHERE user_id=? AND language=? AND completed=1', (request.session['user_id'], language)).fetchone()['c']
    db.execute('UPDATE users SET lessons_completed=? WHERE id=?', (count, request.session['user_id']))
    db.commit(); db.close()
    return redirect(f'/lesson/{lesson_id}/?completed=1')


def quiz(request):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    questions = get_quiz(language)
    if request.method == 'POST':
        answers = {str(q['id']): request.POST.get(f"answer_{q['id']}", '') for q in questions}
        result = calculate_result(questions, answers)
        previous = save_attempt(request.session['user_id'], language, result)
        result['previous_percentage'] = previous
        result['improvement'] = round(result['percentage'] - previous, 1) if previous is not None else 0
        return render(request, 'result.html', {'result': result, 'language': language, 'voice': False})
    keyboard_sets = [{'name': name, 'layout': layout} for name, layout in KEYBOARD_LAYOUTS.items()]
    return render(request, 'quiz.html', {'questions': questions, 'language': language, 'keyboard_sets': keyboard_sets})


VOICE_QUIZZES = {
    'English': [
        {'id': 1, 'question': 'Introduce yourself in one or two sentences.', 'expected': 'The learner gives a simple self-introduction.'},
        {'id': 2, 'question': 'Tell me what you do every day.', 'expected': 'The learner describes a simple daily routine.'},
        {'id': 3, 'question': 'Describe your favourite food.', 'expected': 'The learner names a favourite food and gives a simple reason.'},
        {'id': 4, 'question': 'Describe your family briefly.', 'expected': 'The learner gives basic information about family members.'},
        {'id': 5, 'question': 'What is your goal for learning English?', 'expected': 'The learner explains a simple learning goal.'},
    ],
    'Malayalam': [
        {'id': 1, 'question': 'നിങ്ങളെ കുറിച്ച് ഒന്നോ രണ്ടോ വാക്യങ്ങളിൽ പരിചയപ്പെടുത്തുക.', 'expected': 'The learner gives a simple self-introduction in Malayalam.'},
        {'id': 2, 'question': 'നിങ്ങൾ ദിവസവും ചെയ്യുന്ന കാര്യങ്ങൾ പറയുക.', 'expected': 'The learner describes a simple daily routine in Malayalam.'},
        {'id': 3, 'question': 'നിങ്ങളുടെ ഇഷ്ടപ്പെട്ട ഭക്ഷണത്തെക്കുറിച്ച് പറയുക.', 'expected': 'The learner names a favourite food and gives a simple reason in Malayalam.'},
        {'id': 4, 'question': 'നിങ്ങളുടെ കുടുംബത്തെ കുറിച്ച് ചുരുക്കത്തിൽ പറയുക.', 'expected': 'The learner gives basic information about family in Malayalam.'},
        {'id': 5, 'question': 'മലയാളം പഠിക്കുന്നതിന്റെ നിങ്ങളുടെ ലക്ഷ്യം എന്താണ്?', 'expected': 'The learner explains a simple learning goal in Malayalam.'},
    ],
    'Spanish': [
        {'id': 1, 'question': 'Preséntate en una o dos frases.', 'expected': 'The learner gives a simple self-introduction in Spanish.'},
        {'id': 2, 'question': 'Habla sobre lo que haces cada día.', 'expected': 'The learner describes a simple daily routine in Spanish.'},
        {'id': 3, 'question': 'Describe tu comida favorita.', 'expected': 'The learner names a favourite food and gives a simple reason in Spanish.'},
        {'id': 4, 'question': 'Describe brevemente a tu familia.', 'expected': 'The learner gives basic information about family in Spanish.'},
        {'id': 5, 'question': '¿Cuál es tu objetivo al aprender español?', 'expected': 'The learner explains a simple learning goal in Spanish.'},
    ],
}


def voice_quiz(request):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    questions = VOICE_QUIZZES[language]
    if request.method == 'POST':
        details = []
        total_score = 0
        answered = 0
        for q in questions:
            audio = request.FILES.get(f"audio_{q['id']}")
            transcript = ''
            feedback = 'No recording was provided.'
            corrected = ''
            score = 0
            if audio:
                try:
                    transcript = transcribe_audio(audio, language)
                    evaluation = evaluate_voice_answer(q, transcript, language)
                    score = evaluation['score']
                    feedback = evaluation['mistake']
                    corrected = evaluation['corrected']
                    answered += 1
                except Exception as exc:
                    feedback = f'Voice processing failed: {exc}'
            total_score += score
            db = get_db()
            db.execute('INSERT INTO voice_attempts (user_id,language,transcript,feedback) VALUES (?,?,?,?)', (request.session['user_id'], language, transcript, feedback))
            db.commit(); db.close()
            details.append({'question': q['question'], 'your_answer': transcript or 'No recording', 'correct_answer': corrected or 'Speak a natural answer in the target language.', 'correct': score >= 70, 'mistake': feedback, 'explanation': f'Voice score: {score}%.'})
        percentage = round(total_score / len(questions), 1)
        result = {'total': len(questions), 'correct': sum(1 for d in details if d['correct']), 'incorrect': sum(1 for d in details if not d['correct']), 'percentage': percentage, 'details': details, 'previous_percentage': None, 'improvement': 0}
        # Voice quiz is also stored in the normal quiz history so the learner's score remains visible in the dashboard.
        save_attempt(request.session['user_id'], language, result)
        return render(request, 'result.html', {'result': result, 'language': language, 'voice': True})
    return render(request, 'voice_quiz.html', {'questions': questions, 'language': language})


def profile(request):
    guard = require_login(request)
    if guard: return guard
    return render(request, 'profile.html', {'user': user_row(request.session['user_id'])})


def ai_chat(request):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    answer = None; user_message = ''
    history = []
    db = get_db()
    rows = db.execute('SELECT user_message, ai_response FROM ai_messages WHERE user_id=? AND language=? ORDER BY id DESC LIMIT 10', (request.session['user_id'], language)).fetchall()
    db.close()
    for row in reversed(rows):
        history.append({'role': 'user', 'content': row['user_message']})
        history.append({'role': 'assistant', 'content': row['ai_response']})
    if request.method == 'POST':
        user_message = request.POST.get('message', '').strip()
        if user_message:
            answer = ask_ai(user_message, language, history=history)
            db = get_db()
            db.execute('INSERT INTO ai_messages (user_id,language,user_message,ai_response) VALUES (?,?,?,?)', (request.session['user_id'], language, user_message, answer))
            db.commit()
            db.close()
    return render(request, 'ai_chat.html', {'answer': answer, 'user_message': user_message, 'language': language, 'language_code': LANGUAGE_CODES.get(language, 'en'), 'history': history})


def ai_correct(request):
    guard = require_login(request)
    if guard: return guard
    language = request.session.get('language', 'English')
    text = request.POST.get('text', '').strip()
    result = correct_text(text, language)
    return render(request, 'ai_chat.html', {'answer': result.get('corrected', ''), 'user_message': text, 'language': language, 'language_code': LANGUAGE_CODES.get(language, 'en')})


def voice_practice(request):
    guard = require_login(request)
    if guard:
        return guard

    language = request.session.get('language', 'English')
    practice_sentences = {
        'English': 'I am learning English with ORATIO.',
        'Malayalam': 'ഞാൻ ORATIO ഉപയോഗിച്ച് മലയാളം പഠിക്കുകയാണ്.',
        'Spanish': 'Estoy aprendiendo español con ORATIO.',
    }
    target_sentence = practice_sentences.get(language, practice_sentences['English'])
    transcript = None
    feedback = None

    if request.method == 'POST':
        audio = request.FILES.get('audio')
        if not audio:
            feedback = {'score': 0, 'mistake': 'Please record or select an audio file first.', 'corrected': ''}
        else:
            try:
                transcript = transcribe_audio(audio, language)
                evaluation = evaluate_voice_answer(
                    {'question': f'Say this sentence exactly: {target_sentence}',
                     'expected': f'The learner should say: {target_sentence}'},
                    transcript, language
                )
                feedback = evaluation
                db = get_db()
                db.execute(
                    'INSERT INTO voice_attempts (user_id,language,transcript,feedback) VALUES (?,?,?,?)',
                    (request.session['user_id'], language, transcript, json.dumps(evaluation, ensure_ascii=False))
                )
                db.commit()
                db.close()
            except Exception as exc:
                feedback = {'score': 0, 'mistake': str(exc), 'corrected': ''}

    return render(request, 'voice_practice.html', {
        'language': language,
        'language_code': LANGUAGE_CODES.get(language, 'en'),
        'target_sentence': target_sentence,
        'transcript': transcript,
        'feedback': feedback,
    })


def tts(request):
    """Generate pronunciation audio for the selected language."""
    text = request.GET.get('text', '').strip()
    language = request.GET.get('language', 'English')
    if not text:
        return HttpResponse('Text required', status=400)
    if language not in ALLOWED_LANGUAGES:
        return HttpResponse('Unsupported language', status=400)

    key = os.getenv('OPENAI_API_KEY', '')
    if not key:
        return HttpResponse('TTS is not configured. The page will use browser speech as a fallback.', status=503)

    from openai import OpenAI
    client = OpenAI(api_key=key)
    instructions = {
        'English': 'Speak clearly and naturally in English. Use standard English pronunciation.',
        'Malayalam': 'Speak clearly and naturally in Malayalam. Preserve the Malayalam pronunciation of the supplied text.',
        'Spanish': 'Speak clearly and naturally in Spanish. Use standard Spanish pronunciation.',
    }[language]
    try:
        response = client.audio.speech.create(
            model=os.getenv('OPENAI_TTS_MODEL', 'gpt-4o-mini-tts'),
            voice=os.getenv('OPENAI_TTS_VOICE', 'alloy'),
            input=text,
            instructions=instructions,
            response_format='mp3',
        )
        return HttpResponse(response.read(), content_type='audio/mpeg')
    except Exception as exc:
        return HttpResponse(f'TTS failed: {exc}', status=503, content_type='text/plain')


def health(request):
    return JsonResponse({'project': 'ORATIO', 'status': 'running', 'version': '2.0-django'})
