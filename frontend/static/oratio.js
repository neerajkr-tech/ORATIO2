(function () {
  window.googleTranslateElementInit = function () {
    if (!window.google || !google.translate) return;
    var target = document.getElementById('google_translate_element');
    if (!target || target.dataset.initialized === '1') return;
    new google.translate.TranslateElement({
      pageLanguage: 'en',
      includedLanguages: 'en,ml,hi,ta,kn,es',
      autoDisplay: false,
      multilanguagePage: true
    }, 'google_translate_element');
    target.dataset.initialized = '1';
  };

  function chooseGoogleLanguage(code) {
    var select = document.querySelector('.goog-te-combo');
    if (!select) {
      setTimeout(function () { chooseGoogleLanguage(code); }, 500);
      return;
    }
    select.value = code;
    select.dispatchEvent(new Event('change', { bubbles: true }));
  }

  document.addEventListener('DOMContentLoaded', function () {
    var container = document.getElementById('translatorContainer');
    if (container) {
      var toggle = container.querySelector('[data-translate-toggle]');
      var menu = document.getElementById('languageMenu');
      if (toggle && menu) {
        toggle.addEventListener('click', function (e) {
          e.preventDefault();
          e.stopPropagation();
          menu.classList.toggle('show');
        });
        document.addEventListener('click', function (e) {
          if (!container.contains(e.target)) menu.classList.remove('show');
        });
      }
      container.querySelectorAll('[data-translate-code]').forEach(function (button) {
        button.addEventListener('click', function () {
          var code = button.getAttribute('data-translate-code');
          chooseGoogleLanguage(code);
          if (menu) menu.classList.remove('show');
        });
      });
    }
  });

  window.oratioSpeak = function (text, lang, onUnavailable) {
    if (!('speechSynthesis' in window) || !text) {
      if (onUnavailable) onUnavailable();
      return;
    }
    var wanted = (lang || 'en').toLowerCase();
    function speak() {
      var voices = speechSynthesis.getVoices();
      var voice = voices.find(function (v) { return (v.lang || '').toLowerCase() === wanted; }) ||
        voices.find(function (v) { return (v.lang || '').toLowerCase().startsWith(wanted.split('-')[0]); });
      var u = new SpeechSynthesisUtterance(text);
      u.lang = wanted;
      if (voice) u.voice = voice;
      speechSynthesis.cancel();
      speechSynthesis.speak(u);
    }
    if (speechSynthesis.getVoices().length) speak();
    else {
      speechSynthesis.onvoiceschanged = speak;
      setTimeout(speak, 700);
    }
  };
})();
