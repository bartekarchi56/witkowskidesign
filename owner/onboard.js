/*
 * Timbro for owners: the first screens for someone without an account.
 * Welcome → 4 steps (where and language, the card, the business, the account) with Back / Next
 * at the bottom, like a native sign-up. Logged in but with no card yet: the same steps without
 * the account. The answers are kept in localStorage (timbro:draft, the same draft start/ writes)
 * and in the account's metadata, so the card is made even when the email has to be confirmed first.
 *
 *   ONBOARD.welcome()                  → the welcome screen (create, or log in)
 *   ONBOARD.steps({ loggedIn, onDone }) → straight to the steps
 *   ONBOARD.cardFrom(draft)            → makes the card from a draft (Store.saveCard), returns it
 */
I18N.add({
  en: {
    'w.title': 'Your loyalty card, run from your phone.', 'w.lede': 'Stamp cards in Apple and Google Wallet. Results, till and messages in one app.',
    'w.create': 'Create my card', 'w.have': 'I already have an account', 'w.free': '{days} days free · no credit card', 'w.demo': 'Look around the demo',
    'w.step': 'Step {n} of {of}', 'w.back': 'Back', 'w.next': 'Next', 'w.make': 'Create my card', 'w.makeAcc': 'Create account',
    'w.s1t': 'Where are you, and in what language?', 'w.s1p': 'One language for your account: your app, your staff\'s till and what your customers read on their cards.',
    'w.lang': 'Language', 'w.langHint': 'Customers see it on their Wallet cards and in emails. You can change it later.',
    'w.country': 'Country', 'w.countryHint': 'How dates and phone numbers are written.', 'w.currency': 'Currency', 'w.currencyV': 'Euro (EUR)', 'w.currencyHint': 'You pay Timbro in euro.',
    'w.tz': 'Time zone', 'w.tzHint': 'Detected from your device.', 'w.other': 'Other',
    'w.s2t': 'What kind of place is it?', 'w.s2p': 'We start your card with a reward that fits. You can change everything later.',
    'w.reward': 'The reward', 'w.rewardHint': 'What customers get when the card is full.', 'w.stamps': 'Stamps for the reward',
    'w.s3t': 'Now, your business', 'w.s3p': 'The name and the colour your customers see. Both change later.',
    'w.find': 'Find your business on Google Maps', 'w.findPh': 'Type your business\'s name', 'w.findHint': 'We fill in its address for you.', 'w.notThere': 'It\'s not there: I\'ll type the name',
    'w.useMap': 'Search on Google Maps', 'w.searching': 'Searching', 'w.none': 'Nothing found. Try another name, or type it.', 'w.change': 'Change',
    'w.bizName': 'What is your business called?', 'w.bizPh': 'e.g. Caffè Aurora', 'w.bizHint': 'It is the name your customers will see.',
    'w.you': 'And you?', 'w.youPh': 'First and last name', 'w.youHint': 'How we greet you, and the name on your account.',
    'w.mobile': 'Your mobile', 'w.mobileHint': 'So we can call or WhatsApp you about your account. Customers never see it.',
    'w.colour': 'Your colour', 'w.colourHint': 'The background and the stamps of your Wallet card.', 'w.logo': 'Logo', 'w.upload': 'Upload logo', 'w.replace': 'Replace', 'w.remove': 'Remove', 'w.logoHint': 'PNG or JPG, up to 5 MB. Optional.', 'w.logoBig': 'This image is over 5 MB.',
    'w.preview': 'Your card',
    'w.s4t': 'Last step: your account', 'w.s4p': 'Your card is ready. Save it with your email: {days} days free, no credit card.',
    'w.email': 'Email', 'w.pw': 'Password', 'w.pwPh': 'At least 8 characters', 'w.show': 'Show', 'w.hide': 'Hide',
    'w.terms': 'By creating the account you accept the <a href="../legal/" target="_blank" rel="noopener">terms</a> and the <a href="../legal/" target="_blank" rel="noopener">privacy policy</a>.',
    'w.exists': 'There is already an account with this email. <a href="#" data-login>Log in</a>', 'w.pwShort': 'The password needs at least 8 characters.', 'w.emailBad': 'Check the email address.',
    'w.checkT': 'Check your email', 'w.checkP': 'We sent a link to {email}. Tap it and your card opens here, ready.', 'w.checkB': 'Back to log in',
    'w.loginT': 'Welcome back', 'w.loginP': 'Log in to your Timbro account.', 'w.login': 'Log in', 'w.forgot': 'Forgot your password?', 'w.noAcc': 'No account yet? <a href="#" data-create>Create your card</a>',
    'w.wrong': 'Wrong email or password.', 'w.confirm': 'Confirm your email first: open the link we sent you.', 'w.making': 'Making your card', 'w.made': 'Your card is ready'
  },
  it: {
    'w.title': 'La tua carta fedeltà, dal telefono.', 'w.lede': 'Carte timbri in Apple e Google Wallet. Risultati, cassa e messaggi in un\'app.',
    'w.create': 'Crea la mia carta', 'w.have': 'Ho già un account', 'w.free': '{days} giorni gratis · senza carta di credito', 'w.demo': 'Guarda la demo',
    'w.step': 'Passo {n} di {of}', 'w.back': 'Indietro', 'w.next': 'Avanti', 'w.make': 'Crea la mia carta', 'w.makeAcc': 'Crea l\'account',
    'w.s1t': 'Dove sei, e in che lingua?', 'w.s1p': 'Una lingua per il tuo account: la tua app, la cassa dello staff e ciò che i clienti leggono sulle carte.',
    'w.lang': 'Lingua', 'w.langHint': 'I clienti la vedono sulle carte nel Wallet e nelle email. Puoi cambiarla più tardi.',
    'w.country': 'Paese', 'w.countryHint': 'Come si scrivono date e numeri di telefono.', 'w.currency': 'Valuta', 'w.currencyV': 'Euro (EUR)', 'w.currencyHint': 'Paghi Timbro in euro.',
    'w.tz': 'Fuso orario', 'w.tzHint': 'Preso dal tuo dispositivo.', 'w.other': 'Altro',
    'w.s2t': 'Che tipo di locale è?', 'w.s2p': 'Partiamo con un premio adatto. Puoi cambiare tutto più tardi.',
    'w.reward': 'Il premio', 'w.rewardHint': 'Cosa ricevono i clienti quando la carta è piena.', 'w.stamps': 'Timbri per il premio',
    'w.s3t': 'Ora, il tuo locale', 'w.s3p': 'Il nome e il colore che vedono i clienti. Si cambiano più tardi.',
    'w.find': 'Trova il locale su Google Maps', 'w.findPh': 'Scrivi il nome del locale', 'w.findHint': 'L\'indirizzo lo inseriamo noi.', 'w.notThere': 'Non c\'è: scrivo io il nome',
    'w.useMap': 'Cerca su Google Maps', 'w.searching': 'Cerco', 'w.none': 'Nessun risultato. Prova un altro nome, o scrivilo.', 'w.change': 'Cambia',
    'w.bizName': 'Come si chiama il locale?', 'w.bizPh': 'es. Caffè Aurora', 'w.bizHint': 'È il nome che vedono i clienti.',
    'w.you': 'E tu?', 'w.youPh': 'Nome e cognome', 'w.youHint': 'Come ti salutiamo, e il nome sul tuo account.',
    'w.mobile': 'Il tuo cellulare', 'w.mobileHint': 'Per chiamarti o scriverti su WhatsApp per l\'account. I clienti non lo vedono mai.',
    'w.colour': 'Il tuo colore', 'w.colourHint': 'Lo sfondo e i timbri della carta nel Wallet.', 'w.logo': 'Logo', 'w.upload': 'Carica il logo', 'w.replace': 'Sostituisci', 'w.remove': 'Togli', 'w.logoHint': 'PNG o JPG, fino a 5 MB. Facoltativo.', 'w.logoBig': 'L\'immagine supera i 5 MB.',
    'w.preview': 'La tua carta',
    'w.s4t': 'Ultimo passo: il tuo account', 'w.s4p': 'La carta è pronta. Salvala con la tua email: {days} giorni gratis, senza carta di credito.',
    'w.email': 'Email', 'w.pw': 'Password', 'w.pwPh': 'Almeno 8 caratteri', 'w.show': 'Mostra', 'w.hide': 'Nascondi',
    'w.terms': 'Creando l\'account accetti i <a href="../legal/" target="_blank" rel="noopener">termini</a> e l\'<a href="../legal/" target="_blank" rel="noopener">informativa privacy</a>.',
    'w.exists': 'Esiste già un account con questa email. <a href="#" data-login>Accedi</a>', 'w.pwShort': 'La password deve avere almeno 8 caratteri.', 'w.emailBad': 'Controlla l\'indirizzo email.',
    'w.checkT': 'Controlla la tua email', 'w.checkP': 'Abbiamo mandato un link a {email}. Toccalo e la tua carta si apre qui, pronta.', 'w.checkB': 'Torna all\'accesso',
    'w.loginT': 'Bentornato', 'w.loginP': 'Accedi al tuo account Timbro.', 'w.login': 'Accedi', 'w.forgot': 'Password dimenticata?', 'w.noAcc': 'Non hai un account? <a href="#" data-create>Crea la tua carta</a>',
    'w.wrong': 'Email o password sbagliate.', 'w.confirm': 'Prima conferma l\'email: apri il link che ti abbiamo mandato.', 'w.making': 'Creo la tua carta', 'w.made': 'La tua carta è pronta'
  },
  pl: {
    'w.title': 'Twoja karta lojalnościowa w telefonie.', 'w.lede': 'Karty z pieczątkami w Apple i Google Wallet. Wyniki, kasa i wiadomości w jednej aplikacji.',
    'w.create': 'Stwórz moją kartę', 'w.have': 'Mam już konto', 'w.free': '{days} dni za darmo · bez karty płatniczej', 'w.demo': 'Zobacz demo',
    'w.step': 'Krok {n} z {of}', 'w.back': 'Wstecz', 'w.next': 'Dalej', 'w.make': 'Stwórz moją kartę', 'w.makeAcc': 'Załóż konto',
    'w.s1t': 'Gdzie jesteś i w jakim języku?', 'w.s1p': 'Jeden język dla konta: Twoja aplikacja, kasa obsługi i to, co klienci czytają na kartach.',
    'w.lang': 'Język', 'w.langHint': 'Klienci widzą go na kartach w Wallet i w e-mailach. Możesz go później zmienić.',
    'w.country': 'Kraj', 'w.countryHint': 'Jak zapisujemy daty i numery telefonów.', 'w.currency': 'Waluta', 'w.currencyV': 'Złoty (PLN)', 'w.currencyHint': 'Za Timbro płacisz w złotych.',
    'w.tz': 'Strefa czasowa', 'w.tzHint': 'Pobrana z Twojego urządzenia.', 'w.other': 'Inny',
    'w.s2t': 'Jaki to lokal?', 'w.s2p': 'Zaczynamy od pasującej nagrody. Wszystko możesz później zmienić.',
    'w.reward': 'Nagroda', 'w.rewardHint': 'Co klienci dostają, gdy karta jest pełna.', 'w.stamps': 'Pieczątki do nagrody',
    'w.s3t': 'Teraz Twój lokal', 'w.s3p': 'Nazwa i kolor, które widzą klienci. Oba zmienisz później.',
    'w.find': 'Znajdź lokal w Mapach Google', 'w.findPh': 'Wpisz nazwę lokalu', 'w.findHint': 'Adres uzupełnimy za Ciebie.', 'w.notThere': 'Nie ma go: wpiszę nazwę',
    'w.useMap': 'Szukaj w Mapach Google', 'w.searching': 'Szukam', 'w.none': 'Nic nie znaleziono. Spróbuj innej nazwy albo ją wpisz.', 'w.change': 'Zmień',
    'w.bizName': 'Jak nazywa się lokal?', 'w.bizPh': 'np. Kawiarnia Jutrzenka', 'w.bizHint': 'Tę nazwę zobaczą klienci.',
    'w.you': 'A Ty?', 'w.youPh': 'Imię i nazwisko', 'w.youHint': 'Jak się do Ciebie zwracamy i nazwa na koncie.',
    'w.mobile': 'Twój telefon', 'w.mobileHint': 'Żebyśmy mogli zadzwonić lub napisać na WhatsAppie w sprawie konta. Klienci go nie widzą.',
    'w.colour': 'Twój kolor', 'w.colourHint': 'Tło i pieczątki Twojej karty w Wallet.', 'w.logo': 'Logo', 'w.upload': 'Dodaj logo', 'w.replace': 'Zamień', 'w.remove': 'Usuń', 'w.logoHint': 'PNG lub JPG, do 5 MB. Opcjonalnie.', 'w.logoBig': 'Obraz ma ponad 5 MB.',
    'w.preview': 'Twoja karta',
    'w.s4t': 'Ostatni krok: Twoje konto', 'w.s4p': 'Karta jest gotowa. Zapisz ją swoim e-mailem: {days} dni za darmo, bez karty płatniczej.',
    'w.email': 'E-mail', 'w.pw': 'Hasło', 'w.pwPh': 'Co najmniej 8 znaków', 'w.show': 'Pokaż', 'w.hide': 'Ukryj',
    'w.terms': 'Zakładając konto, akceptujesz <a href="../legal/" target="_blank" rel="noopener">regulamin</a> i <a href="../legal/" target="_blank" rel="noopener">politykę prywatności</a>.',
    'w.exists': 'Konto z tym e-mailem już istnieje. <a href="#" data-login>Zaloguj się</a>', 'w.pwShort': 'Hasło musi mieć co najmniej 8 znaków.', 'w.emailBad': 'Sprawdź adres e-mail.',
    'w.checkT': 'Sprawdź skrzynkę', 'w.checkP': 'Wysłaliśmy link na {email}. Dotknij go, a karta otworzy się tutaj, gotowa.', 'w.checkB': 'Wróć do logowania',
    'w.loginT': 'Witaj ponownie', 'w.loginP': 'Zaloguj się do konta Timbro.', 'w.login': 'Zaloguj się', 'w.forgot': 'Nie pamiętasz hasła?', 'w.noAcc': 'Nie masz konta? <a href="#" data-create>Stwórz kartę</a>',
    'w.wrong': 'Zły e-mail lub hasło.', 'w.confirm': 'Najpierw potwierdź e-mail: otwórz link, który wysłaliśmy.', 'w.making': 'Tworzę Twoją kartę', 'w.made': 'Twoja karta jest gotowa'
  },
  es: {
    'w.title': 'Tu tarjeta de fidelidad, desde el móvil.', 'w.lede': 'Tarjetas de sellos en Apple y Google Wallet. Resultados, caja y mensajes en una app.',
    'w.create': 'Crear mi tarjeta', 'w.have': 'Ya tengo una cuenta', 'w.free': '{days} días gratis · sin tarjeta de crédito', 'w.demo': 'Ver la demo',
    'w.step': 'Paso {n} de {of}', 'w.back': 'Atrás', 'w.next': 'Siguiente', 'w.make': 'Crear mi tarjeta', 'w.makeAcc': 'Crear la cuenta',
    'w.s1t': '¿Dónde estás, y en qué idioma?', 'w.s1p': 'Un idioma para tu cuenta: tu app, la caja de tu personal y lo que tus clientes leen en sus tarjetas.',
    'w.lang': 'Idioma', 'w.langHint': 'Los clientes lo ven en sus tarjetas del Wallet y en los emails. Puedes cambiarlo después.',
    'w.country': 'País', 'w.countryHint': 'Cómo se escriben las fechas y los teléfonos.', 'w.currency': 'Moneda', 'w.currencyV': 'Euro (EUR)', 'w.currencyHint': 'Pagas Timbro en euros.',
    'w.tz': 'Zona horaria', 'w.tzHint': 'Tomada de tu dispositivo.', 'w.other': 'Otro',
    'w.s2t': '¿Qué tipo de local es?', 'w.s2p': 'Empezamos tu tarjeta con un premio adecuado. Puedes cambiarlo todo después.',
    'w.reward': 'El premio', 'w.rewardHint': 'Lo que reciben los clientes cuando la tarjeta está completa.', 'w.stamps': 'Sellos para el premio',
    'w.s3t': 'Ahora, tu negocio', 'w.s3p': 'El nombre y el color que ven tus clientes. Los dos se cambian después.',
    'w.find': 'Busca tu negocio en Google Maps', 'w.findPh': 'Escribe el nombre de tu negocio', 'w.findHint': 'Rellenamos la dirección por ti.', 'w.notThere': 'No aparece: escribo el nombre',
    'w.useMap': 'Buscar en Google Maps', 'w.searching': 'Buscando', 'w.none': 'Sin resultados. Prueba otro nombre, o escríbelo.', 'w.change': 'Cambiar',
    'w.bizName': '¿Cómo se llama tu negocio?', 'w.bizPh': 'p. ej. Café Aurora', 'w.bizHint': 'Es el nombre que verán tus clientes.',
    'w.you': '¿Y tú?', 'w.youPh': 'Nombre y apellidos', 'w.youHint': 'Cómo te saludamos, y el nombre de tu cuenta.',
    'w.mobile': 'Tu móvil', 'w.mobileHint': 'Para llamarte o escribirte por WhatsApp sobre tu cuenta. Los clientes nunca lo ven.',
    'w.colour': 'Tu color', 'w.colourHint': 'El fondo y los sellos de tu tarjeta del Wallet.', 'w.logo': 'Logo', 'w.upload': 'Subir logo', 'w.replace': 'Cambiar', 'w.remove': 'Quitar', 'w.logoHint': 'PNG o JPG, hasta 5 MB. Opcional.', 'w.logoBig': 'Esta imagen pesa más de 5 MB.',
    'w.preview': 'Tu tarjeta',
    'w.s4t': 'Último paso: tu cuenta', 'w.s4p': 'Tu tarjeta está lista. Guárdala con tu email: {days} días gratis, sin tarjeta de crédito.',
    'w.email': 'Email', 'w.pw': 'Contraseña', 'w.pwPh': 'Al menos 8 caracteres', 'w.show': 'Mostrar', 'w.hide': 'Ocultar',
    'w.terms': 'Al crear la cuenta aceptas los <a href="../legal/" target="_blank" rel="noopener">términos</a> y la <a href="../legal/" target="_blank" rel="noopener">política de privacidad</a>.',
    'w.exists': 'Ya existe una cuenta con este email. <a href="#" data-login>Inicia sesión</a>', 'w.pwShort': 'La contraseña necesita al menos 8 caracteres.', 'w.emailBad': 'Revisa el email.',
    'w.checkT': 'Revisa tu email', 'w.checkP': 'Hemos enviado un enlace a {email}. Tócalo y tu tarjeta se abre aquí, lista.', 'w.checkB': 'Volver a iniciar sesión',
    'w.loginT': 'Hola de nuevo', 'w.loginP': 'Inicia sesión en tu cuenta de Timbro.', 'w.login': 'Iniciar sesión', 'w.forgot': '¿Has olvidado la contraseña?', 'w.noAcc': '¿Aún sin cuenta? <a href="#" data-create>Crea tu tarjeta</a>',
    'w.wrong': 'Email o contraseña incorrectos.', 'w.confirm': 'Primero confirma tu email: abre el enlace que te hemos enviado.', 'w.making': 'Creando tu tarjeta', 'w.made': 'Tu tarjeta está lista'
  },
  ru: {
    'w.title': 'Ваша карта лояльности в телефоне.', 'w.lede': 'Карты со штампами в Apple и Google Wallet. Результаты, касса и сообщения в одном приложении.',
    'w.create': 'Создать мою карту', 'w.have': 'У меня уже есть аккаунт', 'w.free': '{days} дней бесплатно · без банковской карты', 'w.demo': 'Посмотреть демо',
    'w.step': 'Шаг {n} из {of}', 'w.back': 'Назад', 'w.next': 'Далее', 'w.make': 'Создать мою карту', 'w.makeAcc': 'Создать аккаунт',
    'w.s1t': 'Где вы и на каком языке?', 'w.s1p': 'Один язык для аккаунта: ваше приложение, касса сотрудников и то, что клиенты читают на картах.',
    'w.lang': 'Язык', 'w.langHint': 'Клиенты видят его на картах в Wallet и в письмах. Его можно изменить позже.',
    'w.country': 'Страна', 'w.countryHint': 'Как записываются даты и номера телефонов.', 'w.currency': 'Валюта', 'w.currencyV': 'Евро (EUR)', 'w.currencyHint': 'Вы платите за Timbro в евро.',
    'w.tz': 'Часовой пояс', 'w.tzHint': 'Определён по вашему устройству.', 'w.other': 'Другая',
    'w.s2t': 'Что у вас за заведение?', 'w.s2p': 'Начнём карту с подходящей награды. Всё можно изменить позже.',
    'w.reward': 'Награда', 'w.rewardHint': 'Что клиенты получают, когда карта заполнена.', 'w.stamps': 'Штампов до награды',
    'w.s3t': 'Теперь ваше заведение', 'w.s3p': 'Название и цвет, которые видят клиенты. Оба можно изменить позже.',
    'w.find': 'Найдите заведение в Google Картах', 'w.findPh': 'Введите название заведения', 'w.findHint': 'Адрес мы заполним сами.', 'w.notThere': 'Его там нет: введу название сам',
    'w.useMap': 'Искать в Google Картах', 'w.searching': 'Ищем', 'w.none': 'Ничего не найдено. Попробуйте другое название или введите его.', 'w.change': 'Изменить',
    'w.bizName': 'Как называется ваше заведение?', 'w.bizPh': 'напр. Кафе Аврора', 'w.bizHint': 'Это название увидят ваши клиенты.',
    'w.you': 'А вы?', 'w.youPh': 'Имя и фамилия', 'w.youHint': 'Как к вам обращаться, и имя в аккаунте.',
    'w.mobile': 'Ваш мобильный', 'w.mobileHint': 'Чтобы позвонить или написать в WhatsApp по поводу аккаунта. Клиенты его не видят.',
    'w.colour': 'Ваш цвет', 'w.colourHint': 'Фон и штампы вашей карты в Wallet.', 'w.logo': 'Логотип', 'w.upload': 'Загрузить логотип', 'w.replace': 'Заменить', 'w.remove': 'Убрать', 'w.logoHint': 'PNG или JPG, до 5 МБ. Необязательно.', 'w.logoBig': 'Изображение больше 5 МБ.',
    'w.preview': 'Ваша карта',
    'w.s4t': 'Последний шаг: ваш аккаунт', 'w.s4p': 'Карта готова. Сохраните её со своим email: {days} дней бесплатно, без банковской карты.',
    'w.email': 'Email', 'w.pw': 'Пароль', 'w.pwPh': 'Не меньше 8 символов', 'w.show': 'Показать', 'w.hide': 'Скрыть',
    'w.terms': 'Создавая аккаунт, вы принимаете <a href="../legal/" target="_blank" rel="noopener">условия</a> и <a href="../legal/" target="_blank" rel="noopener">политику конфиденциальности</a>.',
    'w.exists': 'Аккаунт с этим email уже есть. <a href="#" data-login>Войти</a>', 'w.pwShort': 'В пароле должно быть не меньше 8 символов.', 'w.emailBad': 'Проверьте адрес email.',
    'w.checkT': 'Проверьте почту', 'w.checkP': 'Мы отправили ссылку на {email}. Нажмите на неё, и карта откроется здесь, готовая.', 'w.checkB': 'Вернуться ко входу',
    'w.loginT': 'С возвращением', 'w.loginP': 'Войдите в свой аккаунт Timbro.', 'w.login': 'Войти', 'w.forgot': 'Забыли пароль?', 'w.noAcc': 'Ещё нет аккаунта? <a href="#" data-create>Создайте карту</a>',
    'w.wrong': 'Неверный email или пароль.', 'w.confirm': 'Сначала подтвердите email: откройте ссылку из письма.', 'w.making': 'Создаём вашу карту', 'w.made': 'Ваша карта готова'
  }
});

// The staff side: a worker links their own phone to the place's till with the owner's code.
I18N.add({
  en: {
    'w.staffQ': 'Do you work at a place that uses Timbro?', 'w.staff': 'Link this phone to the till',
    'w.sT': 'Link this phone to the till', 'w.sP': 'Ask the owner for the code. In their Timbro app: More, Till phones, Link a staff phone.',
    'w.sCode': 'Code from the owner', 'w.sName': 'Your name', 'w.sNamePh': 'e.g. Marco', 'w.sNameHint': 'The owner sees it in the list of till phones.',
    'w.sBtn': 'Link this phone', 'w.sBad': 'This code doesn\'t work. Codes last 15 minutes: ask the owner for a new one.', 'w.sShort': 'The code has 8 letters and numbers.',
    'w.sOnly': 'This phone will only scan cards and add stamps. It can\'t see customers or settings.'
  },
  it: {
    'w.staffQ': 'Lavori in un locale che usa Timbro?', 'w.staff': 'Collega questo telefono alla cassa',
    'w.sT': 'Collega questo telefono alla cassa', 'w.sP': 'Chiedi il codice al titolare. Nella sua app Timbro: Altro, Telefoni della cassa, Collega un telefono dello staff.',
    'w.sCode': 'Codice del titolare', 'w.sName': 'Il tuo nome', 'w.sNamePh': 'es. Marco', 'w.sNameHint': 'Il titolare lo vede nell\'elenco dei telefoni della cassa.',
    'w.sBtn': 'Collega questo telefono', 'w.sBad': 'Questo codice non funziona. I codici valgono 15 minuti: chiedine uno nuovo al titolare.', 'w.sShort': 'Il codice ha 8 lettere e numeri.',
    'w.sOnly': 'Questo telefono potrà solo inquadrare le carte e mettere timbri. Non vede clienti né impostazioni.'
  },
  pl: {
    'w.staffQ': 'Pracujesz w lokalu, który używa Timbro?', 'w.staff': 'Połącz ten telefon z kasą',
    'w.sT': 'Połącz ten telefon z kasą', 'w.sP': 'Poproś właściciela o kod. W jego aplikacji Timbro: Więcej, Telefony przy kasie, Połącz telefon obsługi.',
    'w.sCode': 'Kod od właściciela', 'w.sName': 'Twoje imię', 'w.sNamePh': 'np. Marek', 'w.sNameHint': 'Właściciel zobaczy je na liście telefonów przy kasie.',
    'w.sBtn': 'Połącz ten telefon', 'w.sBad': 'Ten kod nie działa. Kody są ważne 15 minut: poproś właściciela o nowy.', 'w.sShort': 'Kod ma 8 liter i cyfr.',
    'w.sOnly': 'Ten telefon będzie tylko skanować karty i dodawać pieczątki. Nie widzi klientów ani ustawień.'
  },
  es: {
    'w.staffQ': '¿Trabajas en un local que usa Timbro?', 'w.staff': 'Vincular este móvil a la caja',
    'w.sT': 'Vincula este móvil a la caja', 'w.sP': 'Pide el código al dueño. En su app Timbro: Más, Móviles de la caja, Vincular un móvil del personal.',
    'w.sCode': 'Código del dueño', 'w.sName': 'Tu nombre', 'w.sNamePh': 'p. ej. Marco', 'w.sNameHint': 'El dueño lo ve en la lista de móviles de la caja.',
    'w.sBtn': 'Vincular este móvil', 'w.sBad': 'Este código no funciona. Los códigos duran 15 minutos: pide uno nuevo al dueño.', 'w.sShort': 'El código tiene 8 letras y números.',
    'w.sOnly': 'Este móvil solo escaneará tarjetas y pondrá sellos. No ve clientes ni ajustes.'
  },
  ru: {
    'w.staffQ': 'Вы работаете в заведении, где есть Timbro?', 'w.staff': 'Привязать этот телефон к кассе',
    'w.sT': 'Привяжите этот телефон к кассе', 'w.sP': 'Попросите код у владельца. В его приложении Timbro: Ещё, Телефоны кассы, Привязать телефон сотрудника.',
    'w.sCode': 'Код от владельца', 'w.sName': 'Ваше имя', 'w.sNamePh': 'напр. Марко', 'w.sNameHint': 'Владелец увидит его в списке телефонов кассы.',
    'w.sBtn': 'Привязать телефон', 'w.sBad': 'Этот код не работает. Коды действуют 15 минут: попросите у владельца новый.', 'w.sShort': 'В коде 8 букв и цифр.',
    'w.sOnly': 'Этот телефон сможет только сканировать карты и ставить штампы. Клиентов и настроек он не видит.'
  }
});

(function () {
  const t = (k, v) => I18N.t(k, v), esc = UI.esc;
  const DRAFT = 'timbro:draft';
  const root = document.getElementById('ob');
  const COLORS = [
    ['#FFFFFF', '#2B32FF'], ['#FFFFFF', '#0B0B0C'], ['#F3EEE4', '#4A2E21'], ['#0B0B0C', '#C9A24A'], ['#EEE5D8', '#6B7262'],
    ['#1C2638', '#F3EDE2'], ['#FBE3E3', '#C8323C'], ['#C9E3A3', '#2F4A2B'], ['#FFF4D6', '#E07A12'], ['#0B0B0C', '#FFFFFF']
  ];
  const COUNTRIES = [['IT', 'Italia', '+39'], ['PL', 'Polska', '+48'], ['GB', 'United Kingdom', '+44'], ['DE', 'Deutschland', '+49'], ['FR', 'France', '+33'], ['ES', 'España', '+34'], ['CH', 'Schweiz', '+41'], ['AT', 'Österreich', '+43'], ['XX', '', '+']];
  const LANGS = [['it', 'Italiano'], ['en', 'English'], ['es', 'Español'], ['pl', 'Polski'], ['ru', 'Русский']];
  const BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>';
  const TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  const PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>';
  const tz = (() => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { return ''; } })();
  const guessCountry = () => ({ it: 'IT', pl: 'PL', es: 'ES' })[I18N.lang] || (/Warsaw/.test(tz) ? 'PL' : /London/.test(tz) ? 'GB' : 'IT');

  // ---------- answers ----------
  const o = { lang: I18N.lang, country: guessCountry(), type: 'caffe', reward: '', stamps: 0, mode: Remote.enabled ? 'search' : 'manual', q: '', place: null,
    name: '', city: '', owner: '', prefix: '', phone: '', colorIx: 0, logo: '', email: '', pw: '' };
  o.prefix = COUNTRIES.find(c => c[0] === o.country)[2];
  const tpl = () => CONFIG.templates.find(x => x.id === o.type) || CONFIG.templates[0];
  const main = (tp = tpl()) => tp[o.lang] || tp.en;
  function cardOf(tp = tpl(), opts = {}) {
    const st = { ...CONFIG.styles[0].look, ...(tp.look || {}) }, m = main(tp);
    const [color, ink] = opts.type ? [st.color, st.ink] : COLORS[o.colorIx];
    return { id: 'preview', ...st, business: opts.type ? m.type : (o.name || t('w.bizPh').replace(/^\S+\s/, '')), title: m.title,
      reward: opts.type ? m.reward : (o.reward || m.reward), stampsNeeded: opts.type ? tp.stamps : (o.stamps || tp.stamps), icon: tp.icon, color, ink, ...(o.logo && !opts.type ? { logo: o.logo } : {}) };
  }
  function draft() {
    const c = cardOf();
    return { v: 1, type: o.type, name: o.name.trim(), city: o.city, title: c.title, reward: c.reward, stamps: c.stampsNeeded, color: c.color, ink: c.ink,
      logo: o.logo, lang: o.lang, country: o.country, tz, address: o.place ? o.place.address : '', placeId: o.place ? o.place.id : '', source: 'owner', at: Date.now() };
  }
  function keepDraft() {
    const d = draft();
    try { localStorage.setItem(DRAFT, JSON.stringify(d)); } catch (e) { try { const { logo, ...rest } = d; localStorage.setItem(DRAFT, JSON.stringify(rest)); } catch (e2) {} }
    return d;
  }

  // The card from a draft (here, start/ or the account's metadata): same rules as the dashboard.
  function cardFrom(d) {
    const tp = CONFIG.templates.find(x => x.id === d.type) || CONFIG.templates[0];
    const lang = I18N.langs.includes(d.lang) ? d.lang : I18N.lang, m = tp[lang] || tp.en;
    const reward = d.reward || m.reward, st = CONFIG.styles[0];
    const card = Store.saveCard({
      business: d.name, plan: 'start', type: tp.id, ...(d.city ? { city: d.city } : {}), title: d.title || m.title, reward, stampsNeeded: +d.stamps || tp.stamps,
      titleEn: lang !== 'en' && !d.title ? tp.en.title : '', rewardEn: lang !== 'en' && reward === m.reward ? tp.en.reward : '', lang,
      icon: tp.icon, style: st.id, ...st.look, ...(tp.look || {}), ...(d.color ? { color: d.color } : {}), ...(d.ink ? { ink: d.ink } : {}), ...(d.logo ? { logo: d.logo } : {})
    });
    try { localStorage.removeItem(DRAFT); } catch (e) {}
    return card;
  }

  // ---------- frame ----------
  let onDone = null, loggedIn = false, at = 0, steps = [];
  const STEPS = { where: viewWhere, card: viewCard, biz: viewBiz, account: viewAccount };
  function open() { root.hidden = false; document.body.classList.add('ob-on'); }
  function close() { root.hidden = true; document.body.classList.remove('ob-on'); root.innerHTML = ''; }
  function screen(html, cls = '') {
    open();
    root.innerHTML = `<div class="ob-screen ${cls}">${html}</div>`;
    root.scrollTop = 0; window.scrollTo(0, 0);
    I18N.switchers();
    return root.firstElementChild;
  }

  // ---------- welcome ----------
  function welcome() {
    const ex = window.EXAMPLES ? [EXAMPLES.list[2], EXAMPLES.list[1], EXAMPLES.client] : [];
    const s = screen(`
      <div class="ob-top"><span class="brand"><span class="brand-mark" aria-hidden="true"></span>Timbro</span><div class="lang" data-langs="it,en,pl"></div></div>
      <div class="w-fan" aria-hidden="true">${ex.map((c, i) => `<div class="w-c w-c${i}">${UI.renderPass(c, null, { stamps: c.on || 5, compact: true })}</div>`).join('')}</div>
      <div class="w-copy"><h1>${t('w.title')}</h1><p>${t('w.lede')}</p></div>
      <div class="w-acts">
        <button class="btn pop block big" type="button" id="w-create">${t('w.create')}</button>
        <button class="btn line block" type="button" id="w-have">${t('w.have')}</button>
        <p class="ob-fine">${t('w.free', { days: CONFIG.trialDays })} · <a href="?demo">${t('w.demo')}</a></p>
        ${Remote.enabled ? `<p class="ob-fine w-staff">${t('w.staffQ')} <button type="button" class="ob-link" id="w-staff">${t('w.staff')}</button></p>` : ''}
      </div>`, 'welcome');
    const st = s.querySelector('#w-staff'); if (st) st.addEventListener('click', staff);
    s.querySelector('#w-create').addEventListener('click', () => stepsFlow({ loggedIn: false, onDone }));
    s.querySelector('#w-have').addEventListener('click', login);
  }

  // ---------- staff: link this phone to the till ----------
  function staff() {
    const s = screen(`
      <div class="ob-top"><button class="ob-icon" type="button" id="s-back" aria-label="${esc(t('w.back'))}">${BACK}</button><div class="lang" data-langs="it,en,pl"></div></div>
      <div class="ob-body"><h1 class="ob-h">${t('w.sT')}</h1><p class="ob-p">${t('w.sP')}</p>
      <form id="s-form" novalidate autocomplete="off">
        <label class="ob-f"><span>${t('w.sCode')}</span><input name="code" class="s-code" placeholder="AB7K2M9Q" autocapitalize="characters" autocorrect="off" spellcheck="false" required></label>
        <label class="ob-f"><span>${t('w.sName')}</span><input name="name" maxlength="40" autocomplete="given-name" placeholder="${esc(t('w.sNamePh'))}"><small class="ob-hint" style="margin:0">${t('w.sNameHint')}</small></label>
        <p class="ob-err" id="s-err" role="alert"></p>
        <button class="btn pop block big" type="submit">${t('w.sBtn')}</button>
      </form>
      <p class="ob-fine" style="margin-top:18px">${t('w.sOnly')}</p></div>`, 's-staff');
    s.querySelector('#s-back').addEventListener('click', welcome);
    const f = s.querySelector('#s-form'), err = s.querySelector('#s-err');
    // A pasted link from the owner's QR (…stamper.html?link=CODE) works too.
    f.code.addEventListener('input', () => {
      const m = f.code.value.match(/[?&]link=([A-Za-z0-9]+)/);
      const v = (m ? m[1] : f.code.value).toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 8);
      if (v !== f.code.value) f.code.value = v;
      err.textContent = '';
    });
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const code = f.code.value.trim().toUpperCase(), btn = f.querySelector('[type=submit]');
      if (code.length !== 8) { err.textContent = t('w.sShort'); f.code.focus(); return; }
      btn.disabled = true; err.textContent = '';
      try { await Remote.linkDevice(code, f.name.value.trim() || 'iPhone'); close(); onDone && onDone({ staff: true }); }
      catch (x) { err.textContent = navigator.onLine === false ? x.message : t('w.sBad'); btn.disabled = false; }
    });
    if (matchMedia('(pointer:fine)').matches) f.code.focus();
  }

  // ---------- log in ----------
  function login() {
    const s = screen(`
      <div class="ob-top"><button class="ob-icon" type="button" id="l-back" aria-label="${esc(t('w.back'))}">${BACK}</button><div class="lang" data-langs="it,en,pl"></div></div>
      <div class="ob-body"><h1 class="ob-h">${t('w.loginT')}</h1><p class="ob-p">${t('w.loginP')}</p>
      <form id="l-form" novalidate>
        <label class="ob-f"><span>${t('w.email')}</span><input name="email" type="email" autocomplete="email" inputmode="email" required></label>
        <label class="ob-f"><span>${t('w.pw')}</span><span class="ob-pw"><input name="password" type="password" autocomplete="current-password" required><button type="button" class="ob-show" data-show>${t('w.show')}</button></span></label>
        <p class="ob-err" id="l-err" role="alert"></p>
        <button class="btn pop block big" type="submit">${t('w.login')}</button>
      </form>
      <p class="ob-fine" style="margin-top:18px"><a href="../app/login.html?next=${encodeURIComponent('owner/')}">${t('w.forgot')}</a></p>
      <p class="ob-fine">${t('w.noAcc')}</p></div>`);
    s.querySelector('#l-back').addEventListener('click', welcome);
    s.querySelector('[data-create]').addEventListener('click', e => { e.preventDefault(); stepsFlow({ loggedIn: false, onDone }); });
    showPw(s);
    const f = s.querySelector('#l-form');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const btn = f.querySelector('[type=submit]'), err = s.querySelector('#l-err');
      if (!f.email.value.trim() || !f.password.value) { err.textContent = t('w.wrong'); return; }
      btn.disabled = true; err.textContent = '';
      if (!Remote.enabled) { close(); onDone && onDone({ login: true }); return; }
      try { await Remote.signIn(f.email.value.trim(), f.password.value); close(); onDone && onDone({ login: true }); }
      catch (x) { err.textContent = /confirm/i.test(x.message) ? t('w.confirm') : /invalid/i.test(x.message) ? t('w.wrong') : x.message; btn.disabled = false; }
    });
    if (matchMedia('(pointer:fine)').matches) f.email.focus();
  }
  function showPw(s) {
    s.querySelectorAll('[data-show]').forEach(b => b.addEventListener('click', () => {
      const i = b.previousElementSibling, on = i.type === 'password';
      i.type = on ? 'text' : 'password'; b.textContent = t(on ? 'w.hide' : 'w.show');
    }));
  }

  // ---------- the steps ----------
  function stepsFlow(opts = {}) {
    loggedIn = !!opts.loggedIn; onDone = opts.onDone || onDone;
    steps = loggedIn ? ['where', 'card', 'biz'] : ['where', 'card', 'biz', 'account'];
    at = 0; draw();
  }
  function valid() {
    const k = steps[at];
    if (k === 'biz') return o.name.trim().length > 1 && o.owner.trim().length > 1 && o.phone.replace(/\D/g, '').length >= 6;
    if (k === 'account') return /^\S+@\S+\.\S+$/.test(o.email.trim()) && o.pw.length >= 8;
    return true;
  }
  function draw(dir = 0) {
    const k = steps[at], last = at === steps.length - 1;
    const s = screen(`
      <div class="ob-top"><span class="brand"><span class="brand-mark" aria-hidden="true"></span>Timbro</span></div>
      <div class="ob-body ${dir < 0 ? 'rev' : dir > 0 ? 'fwd' : ''}">
        <p class="ob-stepn">${t('w.step', { n: at + 1, of: steps.length })}</p>
        <div class="ob-prog" aria-hidden="true">${steps.map((_, i) => `<i class="${i <= at ? 'on' : ''}"></i>`).join('')}</div>
        <div id="ob-step">${STEPS[k]()}</div>
      </div>
      <div class="ob-bar"><div class="ob-bar-in">
        ${at ? `<button class="ob-back" type="button" id="ob-back">${t('w.back')}</button>` : '<span></span>'}
        <button class="btn pop" type="button" id="ob-next">${last ? t(loggedIn ? 'w.make' : 'w.makeAcc') : t('w.next')}</button>
      </div></div>`, 'steps');
    const nx = s.querySelector('#ob-next');
    const sync = () => { nx.disabled = !valid(); };
    WIRE[k](s, sync); sync();
    nx.addEventListener('click', () => go(1));
    const bk = s.querySelector('#ob-back'); if (bk) bk.addEventListener('click', () => go(-1));
    s.querySelector('.ob-body').addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input:not([type=search])') && !nx.disabled && steps[at] !== 'account') { e.preventDefault(); go(1); } });
  }
  async function go(d) {
    if (d > 0 && !valid()) return;
    keepDraft();
    if (d > 0 && at === steps.length - 1) return finish();
    at = Math.max(0, Math.min(steps.length - 1, at + d)); draw(d);
  }

  // Step 1: where and language
  function viewWhere() {
    return `<h1 class="ob-h">${t('w.s1t')}</h1><p class="ob-p">${t('w.s1p')}</p>
      <p class="ob-l">${t('w.lang')}</p>
      <div class="ob-opts" role="radiogroup" aria-label="${esc(t('w.lang'))}">${LANGS.map(([id, n]) => `<button type="button" class="ob-opt" role="radio" data-lang="${id}" aria-checked="${o.lang === id}">${n}</button>`).join('')}</div>
      <p class="ob-hint">${t('w.langHint')}</p>
      <label class="ob-f"><span>${t('w.country')}</span><select name="country">${COUNTRIES.map(([id, n]) => `<option value="${id}"${o.country === id ? ' selected' : ''}>${esc(n || t('w.other'))}</option>`).join('')}</select></label>
      <p class="ob-hint" style="margin-top:-8px">${t('w.countryHint')}</p>
      <label class="ob-f"><span>${t('w.currency')}</span><input value="${esc(t('w.currencyV'))}" disabled></label>
      <p class="ob-hint" style="margin-top:-8px">${t('w.currencyHint')}</p>
      ${tz ? `<label class="ob-f"><span>${t('w.tz')}</span><input value="${esc(tz.replace(/_/g, ' '))}" disabled></label><p class="ob-hint" style="margin-top:-8px">${t('w.tzHint')}</p>` : ''}`;
  }
  // Step 2: the kind of place, the reward
  function viewCard() {
    const tp = tpl();
    return `<h1 class="ob-h">${t('w.s2t')}</h1><p class="ob-p">${t('w.s2p')}</p>
      <div class="ob-types" role="radiogroup" aria-label="${esc(t('w.s2t'))}">${CONFIG.templates.map(x => `<button type="button" class="ob-type" role="radio" data-type="${x.id}" aria-checked="${o.type === x.id}">
        <span class="mini">${UI.renderPass(cardOf(x, { type: true }), null, { stamps: Math.ceil(x.stamps / 2), compact: true })}</span>
        <span class="ob-type-n"><span>${esc((x[o.lang] || x.en).type)}</span><i class="ob-tick">${TICK}</i></span></button>`).join('')}</div>
      <label class="ob-f" style="margin-top:22px"><span>${t('w.reward')}</span><input name="reward" maxlength="40" value="${esc(o.reward || main(tp).reward)}"></label>
      <p class="ob-hint" style="margin-top:-8px">${t('w.rewardHint')}</p>
      <div class="ob-f"><span id="ob-st-l">${t('w.stamps')}</span><div class="ob-stepper" role="group" aria-labelledby="ob-st-l"><button type="button" data-st="-1" aria-label="-1">−</button><output id="ob-st">${o.stamps || tp.stamps}</output><button type="button" data-st="1" aria-label="+1">+</button></div></div>`;
  }
  // Step 3: the business
  function viewBiz() {
    const search = o.mode === 'search' && !o.place;
    return `<h1 class="ob-h">${t('w.s3t')}</h1><p class="ob-p">${t('w.s3p')}</p>
      ${search ? `<label class="ob-f"><span>${t('w.find')}</span><input name="q" type="search" autocomplete="off" placeholder="${esc(t('w.findPh'))}" value="${esc(o.q)}"></label>
        <p class="ob-hint" style="margin-top:-8px">${t('w.findHint')} <button type="button" class="ob-link" id="ob-manual">${t('w.notThere')}</button></p>
        <div class="ob-res" id="ob-res" role="listbox"></div><p class="ob-hint" id="ob-status" aria-live="polite"></p>`
      : o.place ? `<div class="ob-picked">${PIN}<span><b>${esc(o.name)}</b><small>${esc(o.place.address)}</small></span><button type="button" class="ob-link" id="ob-change">${t('w.change')}</button></div>`
      : `${Remote.enabled ? `<p class="ob-hint"><button type="button" class="ob-link" id="ob-map">${t('w.useMap')}</button></p>` : ''}`}
      ${search ? '' : `<label class="ob-f"><span>${t('w.bizName')}</span><input name="name" maxlength="40" autocomplete="organization" placeholder="${esc(t('w.bizPh'))}" value="${esc(o.name)}"></label>
        <p class="ob-hint" style="margin-top:-8px">${t('w.bizHint')}</p>`}
      <label class="ob-f"><span>${t('w.you')}</span><input name="owner" maxlength="60" autocomplete="name" placeholder="${esc(t('w.youPh'))}" value="${esc(o.owner)}"></label>
      <p class="ob-hint" style="margin-top:-8px">${t('w.youHint')}</p>
      <div class="ob-f"><span>${t('w.mobile')}</span><div class="ob-phone"><select name="prefix" aria-label="+">${[...new Set(COUNTRIES.map(c => c[2]))].map(p => `<option${p === o.prefix ? ' selected' : ''}>${p}</option>`).join('')}</select><input name="phone" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="${o.prefix === '+48' ? '512 345 678' : '333 123 4567'}" value="${esc(o.phone)}" aria-label="${esc(t('w.mobile'))}"></div></div>
      <p class="ob-hint" style="margin-top:-8px">${t('w.mobileHint')}</p>
      <p class="ob-l">${t('w.colour')}</p>
      <div class="ob-sw" role="radiogroup" aria-label="${esc(t('w.colour'))}">${COLORS.map(([bg, ink], k) => `<button type="button" role="radio" data-color="${k}" aria-checked="${o.colorIx === k}" aria-label="${bg} ${ink}" style="--bg:${bg};--ink:${ink}"></button>`).join('')}</div>
      <p class="ob-hint">${t('w.colourHint')}</p>
      <p class="ob-l">${t('w.logo')}</p>
      <div class="ob-logo">${o.logo ? `<img src="${o.logo}" alt="">` : '<span class="ob-logo-e"></span>'}
        <label class="btn line small">${t(o.logo ? 'w.replace' : 'w.upload')}<input type="file" accept="image/*" id="ob-file" hidden></label>
        ${o.logo ? `<button type="button" class="ob-link" id="ob-logo-x">${t('w.remove')}</button>` : ''}</div>
      <p class="ob-hint" id="ob-logo-h">${t('w.logoHint')}</p>
      <p class="ob-l">${t('w.preview')}</p>
      <div class="ob-pv" id="ob-pv"></div>`;
  }
  // Step 4: the account
  function viewAccount() {
    return `<h1 class="ob-h">${t('w.s4t')}</h1><p class="ob-p">${t('w.s4p', { days: CONFIG.trialDays })}</p>
      <div class="ob-pv" id="ob-pv" style="margin-bottom:20px"></div>
      <label class="ob-f"><span>${t('w.email')}</span><input name="email" type="email" inputmode="email" autocomplete="email" value="${esc(o.email)}"></label>
      <label class="ob-f"><span>${t('w.pw')}</span><span class="ob-pw"><input name="pw" type="password" autocomplete="new-password" minlength="8" placeholder="${esc(t('w.pwPh'))}" value="${esc(o.pw)}"><button type="button" class="ob-show" data-show>${t('w.show')}</button></span></label>
      <p class="ob-err" id="ob-err" role="alert"></p>
      <p class="ob-hint">${t('w.terms')}</p>`;
  }

  function preview(s) {
    const box = s.querySelector('#ob-pv'); if (!box) return;
    const c = cardOf();
    box.innerHTML = `<div class="ob-fit">${UI.renderPass(c, null, { stamps: Math.min(3, c.stampsNeeded - 1), compact: true })}</div>`;
    const f = box.firstElementChild, p = f.querySelector('.pass'), k = Math.min(1, f.clientWidth / 340);
    p.style.transform = `scale(${k})`; f.style.height = p.offsetHeight * k + 'px';
  }
  function fitMinis(s) {
    s.querySelectorAll('.mini').forEach(m => { const p = m.querySelector('.pass'); const k = m.clientWidth / 340; p.style.transform = `scale(${k})`; m.style.height = p.offsetHeight * k + 'px'; });
  }

  const WIRE = {
    where(s) {
      s.querySelectorAll('[data-lang]').forEach(b => b.addEventListener('click', () => { o.lang = b.dataset.lang; I18N.set(o.lang); draw(); }));
      s.querySelector('[name=country]').addEventListener('change', e => { o.country = e.target.value; o.prefix = COUNTRIES.find(c => c[0] === o.country)[2]; });
    },
    card(s) {
      fitMinis(s);
      const rw = s.querySelector('[name=reward]'), out = s.querySelector('#ob-st');
      s.querySelectorAll('[data-type]').forEach(b => b.addEventListener('click', () => {
        o.type = b.dataset.type; o.stamps = 0; if (!o.rewardTouched) o.reward = '';
        // The colour step starts on this kind of place's own colours.
        const lk = tpl().look, ix = lk ? COLORS.findIndex(([bg, ink]) => bg === lk.color && ink === lk.ink) : -1; if (ix >= 0) o.colorIx = ix;
        s.querySelectorAll('[data-type]').forEach(x => x.setAttribute('aria-checked', String(x === b)));
        if (!o.rewardTouched) rw.value = main().reward;
        out.textContent = tpl().stamps;
      }));
      rw.addEventListener('input', () => { o.reward = rw.value.trim(); o.rewardTouched = !!o.reward; });
      s.querySelectorAll('[data-st]').forEach(b => b.addEventListener('click', () => { o.stamps = Math.max(3, Math.min(20, (o.stamps || tpl().stamps) + +b.dataset.st)); out.textContent = o.stamps; }));
    },
    biz(s, sync) {
      preview(s);
      const on = (sel, ev, fn) => { const el = s.querySelector(sel); if (el) el.addEventListener(ev, fn); };
      on('[name=name]', 'input', e => { o.name = e.target.value; sync(); preview(s); });
      on('[name=owner]', 'input', e => { o.owner = e.target.value; sync(); });
      on('[name=phone]', 'input', e => { o.phone = e.target.value; sync(); });
      on('[name=prefix]', 'change', e => { o.prefix = e.target.value; });
      on('#ob-manual', 'click', () => { o.mode = 'manual'; if (o.q && !o.name) o.name = o.q.slice(0, 40); redraw(s, '[name=name]'); });
      on('#ob-map', 'click', () => { o.mode = 'search'; redraw(s, '[name=q]'); });
      on('#ob-change', 'click', () => { o.place = null; o.mode = 'search'; o.q = o.name; redraw(s, '[name=q]'); });
      s.querySelectorAll('[data-color]').forEach(b => b.addEventListener('click', () => { o.colorIx = +b.dataset.color; s.querySelectorAll('[data-color]').forEach(x => x.setAttribute('aria-checked', String(x === b))); preview(s); }));
      on('#ob-file', 'change', async e => {
        const f = e.target.files[0]; if (!f) return;
        if (f.size > 5e6) { s.querySelector('#ob-logo-h').textContent = t('w.logoBig'); return; }
        try { o.logo = await readLogo(f); redraw(s); } catch (x) { s.querySelector('#ob-logo-h').textContent = 'Error'; }
      });
      on('#ob-logo-x', 'click', () => { o.logo = ''; redraw(s); });
      if (s.querySelector('[name=q]')) mapSearch(s, sync);
    },
    account(s, sync) {
      preview(s); showPw(s);
      s.querySelector('[name=email]').addEventListener('input', e => { o.email = e.target.value; sync(); });
      s.querySelector('[name=pw]').addEventListener('input', e => { o.pw = e.target.value; sync(); });
    }
  };
  // Same step again (keeps the scroll), e.g. after picking a place or a logo.
  function redraw(s, focus) {
    const y = root.scrollTop || window.scrollY;
    const box = s.querySelector('#ob-step'); box.innerHTML = STEPS[steps[at]]();
    const nx = s.querySelector('#ob-next'); WIRE[steps[at]](s, () => { nx.disabled = !valid(); }); nx.disabled = !valid();
    window.scrollTo(0, y);
    if (focus) { const f = s.querySelector(focus); if (f) f.focus({ preventScroll: true }); }
  }

  // Google Maps (edge function `places`): any error falls back to typing the name.
  let seq = 0, timer = 0, session = '';
  const places = body => { if (!session) session = (crypto.randomUUID ? crypto.randomUUID() : String(Math.random()).slice(2)); return Remote.places({ ...body, session, lang: o.lang }).then(r => { if (r && r.error) throw new Error(r.error); return r; }); };
  function mapSearch(s, sync) {
    const q = s.querySelector('[name=q]'), list = s.querySelector('#ob-res'), status = s.querySelector('#ob-status');
    const drawList = items => {
      list.innerHTML = items.map((p, k) => `<button type="button" class="ob-r" role="option" data-k="${k}">${PIN}<span><b>${esc(p.name)}</b><small>${esc(p.address)}</small></span></button>`).join('');
      list.querySelectorAll('.ob-r').forEach(b => b.addEventListener('click', () => pick(items[+b.dataset.k], s)));
    };
    const run = async () => {
      const text = q.value.trim(); o.q = text;
      if (text.length < 2) { drawList([]); status.textContent = ''; return; }
      const n = ++seq; status.textContent = t('w.searching');
      try { const r = await places({ action: 'search', q: text }); if (n !== seq) return; drawList(r.places || []); status.textContent = (r.places || []).length ? '' : t('w.none'); }
      catch (e) { if (n !== seq) return; o.mode = 'manual'; if (o.q && !o.name) o.name = o.q.slice(0, 40); redraw(s, '[name=name]'); }
    };
    q.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, 280); });
    if (o.q) run();
  }
  async function pick(p, s) {
    o.name = p.name.slice(0, 40); o.place = { id: p.id, address: p.address }; o.mode = 'manual';
    try { const d = await places({ action: 'place', id: p.id }); o.place.address = d.address || p.address; o.city = d.city || o.city; if (d.lat != null) { o.place.lat = d.lat; o.place.lng = d.lng; } } catch (e) {}
    session = '';
    redraw(s, '[name=owner]');
  }
  function readLogo(file) {
    return new Promise((res, rej) => {
      const r = new FileReader(); r.onerror = rej;
      r.onload = () => { const img = new Image(); img.onerror = rej; img.onload = () => {
        const k = Math.min(1, 640 / img.width, 240 / img.height), cv = document.createElement('canvas');
        cv.width = Math.max(1, Math.round(img.width * k)); cv.height = Math.max(1, Math.round(img.height * k));
        cv.getContext('2d').drawImage(img, 0, 0, cv.width, cv.height); res(cv.toDataURL('image/png'));
      }; img.src = r.result; };
      r.readAsDataURL(file);
    });
  }

  // ---------- the end: make the card (and the account) ----------
  async function finish() {
    const s = root.firstElementChild, nx = s.querySelector('#ob-next'), d = keepDraft();
    const phone = `${o.prefix} ${o.phone.trim()}`.trim();
    if (loggedIn || !Remote.enabled) {
      const card = cardFrom(d); close(); UI.toast(t('w.made')); onDone && onDone({ card });
      return;
    }
    const err = s.querySelector('#ob-err');
    nx.disabled = true; err.textContent = '';
    const { logo, ...meta } = d;
    try {
      const r = await Remote.signUp(o.email.trim(), o.pw, {
        name: o.owner.trim(), business: d.name, type: d.type, city: d.city, address: (d.address || '').slice(0, 100), phone, instagram: '',
        lang: d.lang, country: o.country, tz, source: 'owner', card: meta
      }, 'owner/');
      if (r.user && Array.isArray(r.user.identities) && !r.user.identities.length) { err.innerHTML = t('w.exists'); err.querySelector('[data-login]').addEventListener('click', e => { e.preventDefault(); login(); }); nx.disabled = false; return; }
      if (r.session) { close(); onDone && onDone({ signup: true }); return; }
      const c = screen(`<div class="ob-top"><span class="brand"><span class="brand-mark" aria-hidden="true"></span>Timbro</span></div>
        <div class="ob-body ob-center"><div class="ob-mail" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 7 8.5-7"/></svg></div>
        <h1 class="ob-h">${t('w.checkT')}</h1><p class="ob-p">${esc(t('w.checkP', { email: o.email.trim() }))}</p>
        <button class="btn line block" type="button" id="ob-tologin">${t('w.checkB')}</button></div>`);
      c.querySelector('#ob-tologin').addEventListener('click', login);
    } catch (x) {
      err.textContent = /password/i.test(x.message) ? t('w.pwShort') : /email/i.test(x.message) ? t('w.emailBad') : x.message;
      nx.disabled = false;
    }
  }

  document.addEventListener('langchange', () => { if (!root.hidden && root.querySelector('.welcome')) welcome(); else if (!root.hidden && root.querySelector('.s-staff')) staff(); else if (!root.hidden && root.querySelector('.steps')) { o.lang = I18N.lang; draw(); } });
  window.ONBOARD = { welcome: (opts = {}) => { onDone = opts.onDone || onDone; welcome(); }, steps: stepsFlow, login: (opts = {}) => { onDone = opts.onDone || onDone; login(); }, staff: (opts = {}) => { onDone = opts.onDone || onDone; staff(); }, cardFrom, close };
})();
