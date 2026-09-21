import re
import unicodedata
from backend.database import get_db

QUIZZES = {
    'English': [
        {'id': 1, 'question': "What is the past tense of 'go'?", 'answer': 'went', 'explanation': "The past tense of 'go' is 'went'."},
        {'id': 2, 'question': 'Complete: I ___ a student.', 'answer': 'am', 'explanation': "Use 'am' with 'I'."},
        {'id': 3, 'question': "What does 'improve' mean?", 'answer': 'become better', 'alternatives': ['get better', 'to become better'], 'explanation': "'Improve' means to become better."},
        {'id': 4, 'question': 'Complete: She ___ to college every day.', 'answer': 'goes', 'explanation': "With 'she', use 'goes'."},
        {'id': 5, 'question': "What is the opposite of 'difficult'?", 'answer': 'easy', 'explanation': "The opposite of 'difficult' is 'easy'."},
        {'id': 6, 'question': 'Complete: They ___ studying yesterday.', 'answer': 'were', 'explanation': "Use 'were' with 'they'."},
        {'id': 7, 'question': "What does 'evidence' mean?", 'answer': 'information supporting a claim', 'alternatives': ['proof', 'information that supports a claim'], 'explanation': 'Evidence is information or facts that support a claim.'},
        {'id': 8, 'question': 'Complete: I ___ visit Spain next year.', 'answer': 'will', 'explanation': "Use 'will' for a future action."},
        {'id': 9, 'question': "What does 'confident' mean?", 'answer': 'sure', 'alternatives': ['certain', 'self assured', 'self-assured'], 'explanation': 'Confident means feeling sure about yourself.'},
        {'id': 10, 'question': 'Complete: If I study, I ___ improve.', 'answer': 'will', 'explanation': "Use 'will' in this first conditional."},
    ],
    'Malayalam': [
        {'id': 1, 'question': "'house' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'വീട്', 'explanation': "'house' എന്നതിന്റെ മലയാളം 'വീട്' ആണ്."},
        {'id': 2, 'question': "'water' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'വെള്ളം', 'explanation': "'water' എന്നതിന്റെ മലയാളം 'വെള്ളം' ആണ്."},
        {'id': 3, 'question': "'book' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'പുസ്തകം', 'explanation': "'book' എന്നതിന്റെ മലയാളം 'പുസ്തകം' ആണ്."},
        {'id': 4, 'question': "'friend' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'സുഹൃത്ത്', 'explanation': "'friend' എന്നതിന്റെ മലയാളം 'സുഹൃത്ത്' ആണ്."},
        {'id': 5, 'question': "'school' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'സ്കൂൾ', 'explanation': "'school' എന്നതിന്റെ മലയാളം 'സ്കൂൾ' ആണ്."},
        {'id': 6, 'question': "'food' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'ഭക്ഷണം', 'explanation': "'food' എന്നതിന്റെ മലയാളം 'ഭക്ഷണം' ആണ്."},
        {'id': 7, 'question': "'family' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'കുടുംബം', 'explanation': "'family' എന്നതിന്റെ മലയാളം 'കുടുംബം' ആണ്."},
        {'id': 8, 'question': "'mother' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'അമ്മ', 'explanation': "'mother' എന്നതിന്റെ മലയാളം 'അമ്മ' ആണ്."},
        {'id': 9, 'question': "'father' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'അച്ഛൻ', 'explanation': "'father' എന്നതിന്റെ മലയാളം 'അച്ഛൻ' ആണ്."},
        {'id': 10, 'question': "'study' എന്നതിന്റെ മലയാളം എന്താണ്?", 'answer': 'പഠിക്കുക', 'alternatives': ['പഠിക്കൂ'], 'explanation': "'study' എന്നതിന്റെ മലയാളം 'പഠിക്കുക' ആണ്."},
    ],
    'Spanish': [
        {'id': 1, 'question': "¿Cómo se dice 'hello' en español?", 'answer': 'hola', 'explanation': "'Hello' se dice 'hola'."},
        {'id': 2, 'question': "¿Cómo se dice 'thank you' en español?", 'answer': 'gracias', 'alternatives': ['muchas gracias'], 'explanation': "'Thank you' se dice 'gracias'."},
        {'id': 3, 'question': "¿Cómo se dice 'house' en español?", 'answer': 'casa', 'explanation': "'House' se dice 'casa'."},
        {'id': 4, 'question': "¿Cómo se dice 'water' en español?", 'answer': 'agua', 'explanation': "'Water' se dice 'agua'."},
        {'id': 5, 'question': "¿Cómo se dice 'book' en español?", 'answer': 'libro', 'explanation': "'Book' se dice 'libro'."},
        {'id': 6, 'question': "¿Cómo se dice 'friend' en español?", 'answer': 'amigo', 'alternatives': ['amiga'], 'explanation': "'Friend' se dice 'amigo' o 'amiga'."},
        {'id': 7, 'question': "¿Cómo se dice 'family' en español?", 'answer': 'familia', 'explanation': "'Family' se dice 'familia'."},
        {'id': 8, 'question': "¿Cómo se dice 'food' en español?", 'answer': 'comida', 'explanation': "'Food' se dice 'comida'."},
        {'id': 9, 'question': "¿Cómo se dice 'school' en español?", 'answer': 'escuela', 'explanation': "'School' se dice 'escuela'."},
        {'id': 10, 'question': "¿Cómo se dice 'mother' en español?", 'answer': 'madre', 'explanation': "'Mother' se dice 'madre'."},
    ],
}


def get_quiz(language):
    return QUIZZES.get(language, QUIZZES['English'])


def normalize(value):
    if value is None:
        return ''
    value = unicodedata.normalize('NFKC', str(value)).strip().lower()
    value = re.sub(r"[.,!?;:\"'`]+", '', value)
    return re.sub(r'\s+', ' ', value).strip()


MALAYALAM_LATIN_ALTERNATIVES = {
    1: ['veedu'],
    2: ['vellam'],
    3: ['pusthakam', 'pustakam'],
    4: ['suhruth', 'suhruthu'],
    5: ['school', 'skool'],
    6: ['bhakshanam'],
    7: ['kudumbam'],
    8: ['amma'],
    9: ['achan'],
    10: ['padikkuka', 'padikku'],
}

def check_answer(user_answer, question):
    accepted = [question.get('answer', '')] + question.get('alternatives', [])
    if question.get('id') in MALAYALAM_LATIN_ALTERNATIVES and question.get('question', '').find('മലയാളം') >= 0:
        accepted += MALAYALAM_LATIN_ALTERNATIVES[question['id']]
    return normalize(user_answer) in {normalize(x) for x in accepted}


def calculate_result(questions, answers):
    correct = 0
    details = []
    for question in questions:
        qid = str(question['id'])
        raw = answers.get(qid, '')
        ok = check_answer(raw, question)
        if ok:
            correct += 1
        mistake = '' if ok else ('No answer was provided.' if not raw.strip() else question.get('explanation', 'The answer is not correct.'))
        details.append({'question': question['question'], 'your_answer': raw, 'correct_answer': question['answer'], 'correct': ok, 'mistake': mistake, 'explanation': question.get('explanation', '')})
    total = len(questions)
    percentage = round(correct / total * 100, 1) if total else 0
    return {'total': total, 'correct': correct, 'incorrect': total - correct, 'percentage': percentage, 'details': details}


def save_attempt(user_id, language, result):
    db = get_db()
    previous = db.execute('SELECT score FROM quiz_attempts WHERE user_id=? AND language=? ORDER BY id DESC LIMIT 1', (user_id, language)).fetchone()
    previous_score = float(previous['score']) if previous else None
    best = db.execute('SELECT MAX(score) AS best FROM quiz_attempts WHERE user_id=? AND language=?', (user_id, language)).fetchone()
    best_before = float(best['best']) if best and best['best'] is not None else 0
    improvement = round(result['percentage'] - previous_score, 1) if previous_score is not None else 0
    best_score = max(best_before, result['percentage'])
    db.execute('INSERT INTO quiz_attempts (user_id, language, score, correct, total, previous_score, improvement, best_score) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', (user_id, language, result['percentage'], result['correct'], result['total'], previous_score or 0, improvement, best_score))
    db.execute('UPDATE users SET quiz_score=?, quiz_attempts=COALESCE(quiz_attempts,0)+1, best_quiz_score=CASE WHEN COALESCE(best_quiz_score,0) < ? THEN ? ELSE best_quiz_score END WHERE id=?', (result['percentage'], result['percentage'], result['percentage'], user_id))
    db.commit()
    db.close()
    return previous_score
