# Porsche Concept

Концепт-сайт у стилі Porsche: 6 моделей, конфігуратор з анімацією «камери», порівняння моделей, «Мій гараж», кредитний калькулятор з trade‑in, запис на сервіс і тест-драйв. Інтерфейс українською та англійською (перемикач UA / EN).

A Porsche-style concept website: 6 models, a configurator with a "camera" transition, model comparison, "My garage", loan calculator with trade-in, service and test-drive booking. Ukrainian and English UI (UA / EN switch).

## Що нового у v3 / What's new in v3

- **Темна тема** — вмикається автоматично за налаштуваннями системи, перемикач у шапці (з плавним «круговим» переходом), вибір зберігається.
- **«Який Porsche ваш?»** — підбір моделі за 5 запитаннями: найкраща комплектація з відсотком збігу, пояснення «чому» та дві альтернативи; результат можна відкрити в конфігураторі або одразу порівняти.
- **Швидкий пошук** — `Ctrl/⌘ + K` або `/`: сторінки, усі комплектації, збережені конфігурації та дії (тема, мова, гараж, підбір).
- **Колір салону** в конфігураторі (враховується в ціні, підсумку й посиланні; старі посилання працюють).
- **Порівняти з конфігуратора** — поточна комплектація одразу потрапляє в порівняння.
- Шапка переходить у меню-«бургер» на ширині до 1100 px, щоб нічого не наїжджало.

## Що нового у v2 / What's new in v2

- **Порівняння моделей** — до 3 моделей і комплектацій поруч, смуги-індикатори та ★ для найкращого значення.
- **Мій гараж** — збереження конфігурацій (у браузері), повторне відкриття однією кнопкою.
- **Посилання на конфігурацію** — `#/models?c=…` відкриває саме ту комплектацію, колір і опції.
- **Підсумок конфігурації** — лист із ціною, опціями та платежем; друк або збереження в PDF.
- **Колір кузова** тепер змінює акцентну смугу на сцені.
- **Кредит** враховує опції з конфігуратора; діаграма «внесок / тіло / переплата».
- **Trade‑in** — орієнтовна оцінка за віком і пробігом, зарахування в перший внесок.
- **Форми** — підказки біля полів, екрани підтвердження, файл `.ics` для календаря (тест-драйв).
- **Про Porsche** — ключові цифри й більше віх історії.
- Свайп між моделями на телефоні, кращий контраст на мобільних, кнопка «нагору», індикатор прокрутки, заставка.
- Доступність: фокус для клавіатури, `aria`-підписи, посилання «Перейти до змісту», Esc закриває вікна.
- Фото у форматі WebP: файли на ~25% легші (3,9 → 2,9 МБ і 1,6 → 1,3 МБ).

## Збірка / Build

`python3 src/build.py` — збирає `index.html` і `porsche-light.html` з `src/template.html` та фото з `src/photos/` (потрібен Pillow).

> Неофіційний навчальний проєкт, не пов’язаний з Porsche AG. Ціни та характеристики орієнтовні.
> Unofficial learning project, not affiliated with Porsche AG. Prices and specs are approximate.

## Як відкрити / How to open

Скачайте `porsche-light.html` (або `index.html`) і відкрийте його в браузері.
Download `porsche-light.html` (or `index.html`) and open it in a browser.

| Файл / File | Опис / Description |
|---|---|
| `index.html` | Повна версія, фото кращої якості (~3.0 MB) / Full version, higher-quality photos |
| `porsche-light.html` | Полегшена версія (~1.3 MB) / Lighter version |

Обидва файли самодостатні: HTML, CSS, JavaScript і фото (base64) всередині одного файлу. Потрібен інтернет лише для шрифту Jost (Google Fonts).
Both files are self-contained: HTML, CSS, JavaScript and photos (base64) in a single file. Internet is only needed for the Jost font (Google Fonts).

## Технології / Tech

HTML, CSS, vanilla JavaScript — без фреймворків / no frameworks.

## Фото / Photo credits

Головне зображення на головній сторінці надане власником сайту. Інші фото — Wikimedia Commons:
The hero image on the home page was supplied by the site owner. Other photos are from Wikimedia Commons:

| Де / Where | Файл / File | Автор / Author | Ліцензія / License |
|---|---|---|---|
| 911 Carrera | [Porsche 992 Carrera (2).jpg](https://commons.wikimedia.org/wiki/File:Porsche_992_Carrera_(2).jpg) | Alexandre Prevot | CC BY-SA 4.0 |
| Taycan Turbo GT | [Porsche Taycan Turbo GT (53877763941).jpg](https://commons.wikimedia.org/wiki/File:Porsche_Taycan_Turbo_GT_(53877763941).jpg) | David Merrett from Daventry, England | CC BY 2.0 |
| Macan Electric | [Porsche Macan (XAB) IMG 2425.jpg](https://commons.wikimedia.org/wiki/File:Porsche_Macan_(XAB)_IMG_2425.jpg) | Alexander-93 | CC BY-SA 4.0 |
| Cayenne Electric | [Porsche Cayenne Electric IMG 6129.jpg](https://commons.wikimedia.org/wiki/File:Porsche_Cayenne_Electric_IMG_6129.jpg) | Alexander Migl | CC BY-SA 4.0 |
| Panamera | [Porsche 972 IMG 9526.jpg](https://commons.wikimedia.org/wiki/File:Porsche_972_IMG_9526.jpg) | Alexander-93 | CC BY-SA 4.0 |
| Service page — 911 Carrera S | [Porsche 992 Carrera S coupe IMG 5838.jpg](https://commons.wikimedia.org/wiki/File:Porsche_992_Carrera_S_coupe_IMG_5838.jpg) | Alexander Migl | CC BY-SA 4.0 |
| Test drive page — Cayenne Electric | [Porsche Cayenne Electric IMG 8181.jpg](https://commons.wikimedia.org/wiki/File:Porsche_Cayenne_Electric_IMG_8181.jpg) | Alexander Migl | CC BY-SA 4.0 |
| Buy page — Macan | [Porsche Macan (XAB) IMG 2421.jpg](https://commons.wikimedia.org/wiki/File:Porsche_Macan_(XAB)_IMG_2421.jpg) | Alexander-93 | CC BY-SA 4.0 |
| About page — Panamera | [Porsche 972 IMG 9337.jpg](https://commons.wikimedia.org/wiki/File:Porsche_972_IMG_9337.jpg) | Alexander-93 | CC BY-SA 4.0 |
| 718 Cayman GT4 RS | [2024 Porsche 718 Cayman GT4 RS 3.jpg](https://commons.wikimedia.org/wiki/File:2024_Porsche_718_Cayman_GT4_RS_3.jpg) | Calreyn88 | CC BY-SA 4.0 |
