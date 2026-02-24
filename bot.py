import sys
import subprocess

print("Проверка и установка")

try:
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
    from telegram.ext import Application, CommandHandler, CallbackQueryHandler
    print("Библиотека найдена")
except ImportError:
    print("Библиотека не найдена")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-telegram-bot==20.7"])
        print("Установлено!")
        
        from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
        from telegram.ext import Application, CommandHandler, CallbackQueryHandler
    except:
        print("Не удалось установить автоматически")
        sys.exit(1)

BOT_TOKEN = "8468738622:AAE2fCWCaPI7HOUF0b-5WIuHwIsvawTCnDA"

if BOT_TOKEN == "ВАШ_ТОКЕН_ЗДЕСЬ":
    input("\nНажмите Enter для выхода...")
    sys.exit(1)
    
PLACES = [
    {
        "id": 1,
        "name": "🏛️ Следственная тюрьма НКВД",
        "desc": "Мемориальный музей в подвале здания, где в 1923-1944 гг. находилась внутренняя тюрьма Томского городского отдела ОГПУ-НКВД. Единственный в России музей истории политических репрессий, расположенный в реальном здании тюрьмы. Сохранились камеры, карцер, коридоры.",
        "lat": 56.475788,
        "lon": 84.949743,
        "address": "пр. Ленина, 44",
        "hours": "🕒 Вт-Сб 10:00-18:00",
        "tip": "Экскурсии проводятся каждый час. Фотосъемка разрешена."
    },
    {
        "id": 2,
        "name": "🐸 Лягушка-путешественница",
        "desc": "Бронзовая скульптура героини известной сказки Всеволода Гаршина. Лягушка сидит на чемодане с картой мира, в лапках держит зонтик. Установлена в 2013 году у гостиницы 'Томск'. Считается, что если потереть чемодан, поездка будет удачной.",
        "lat": 56.460838,
        "lon": 84.988743,
        "address": "пр. Кирова, 65",
        "hours": "🕒 Круглосуточно",
        "tip": "Отличное фото с лягушкой на память о Томске"
    },
    {
        "id": 3,
        "name": "🐻 Три медведя",
        "desc": "Советская скульптурная композиция 1970-х годов по мотивам сказки. Медведи расположены вокруг пня с ульем. Находится в детском парке 'Солнечный'. Любимое место фотографирования детей и семей.",
        "lat": 56.460996,
        "lon": 84.989039,
        "address": "Кировский район",
        "hours": "🕒 8:00-22:00 (парк)",
        "tip": "Летом вокруг цветут клумбы, зимой медведей украшают"
    },
    {
        "id": 4,
        "name": "👞 Памятник домашним тапочкам",
        "desc": "Гигантские бронзовые тапочки размером 90 см. Установлены в 2006 году у входа в гостиницу 'Томск'. Символизируют домашний уют и гостеприимство. Есть традиция: новые жильцы гостиницы фотографируются в тапочках.",
        "lat": 56.46096,
        "lon": 84.988857,
        "address": "просп. Кирова, 64",
        "hours": "🕒 Круглосуточно",
        "tip": "Попробуйте 'надеть' тапочки - получится забавное фото"
    },
    {
        "id": 5,
        "name": "🎖️ Памятник Фёдору Зинченко",
        "desc": "Памятник первому коменданту Рейхстага, уроженцу Томской области. Установлен в 2015 году. Бронзовый бюст на гранитном постаменте с надписью 'Комендант Рейхстага'. Рядом - стела с информацией о его подвиге.",
        "lat": 56.461395,
        "lon": 84.989339,
        "address": "просп. Кирова, 64",
        "hours": "🕒 Круглосуточно",
        "tip": "Рядом есть стенд с исторической справкой"
    },
    {
        "id": 6,
        "name": "👨‍🔧 Памятник дяде Коле",
        "desc": "Памятник реальному человеку - Николаю Пустынскому, слесарю-водопроводчику, который 40 лет работал в ЖЭУ-3. Установлен в 2010 году. Бронзовая фигура с газовым ключом в руках стоит на канализационном люке.",
        "lat": 56.482852,
        "lon": 84.94861,
        "address": "пер. Нахановича, 8",
        "hours": "🕒 Круглосуточно",
        "tip": "Если потереть ключ - будет удача в домашних делах"
    },
    {
        "id": 7,
        "name": "😺 Памятник Счастью",
        "desc": "Скульптура волка из мультфильма 'Жил-был пёс'. Волк лежит с довольной улыбкой и говорит 'Щастье есть, оно не может не есть!'. Установлен в 2005 году. При нажатии на кнопку волк произносит 8 разных фраз из мультфильма.",
        "lat": 56.477329,
        "lon": 84.991911,
        "address": "ул. Шевченко",
        "hours": "🕒 Круглосуточно",
        "tip": "Нажмите кнопку на постаменте, чтобы услышать фразы!"
    },
    {
        "id": 8,
        "name": "📚 Библиотека Русь",
        "desc": "Муниципальная библиотека «Русь» — культурный центр в Советском районе Томска, ориентированный на просвещение, семейный досуг и продвижение краеведческой литературы.",
        "lat": 56.4961,
        "lon": 85.073816,
        "address": "​ДК Томский перекресток​, Улица Баумана, 20",
        "hours": "Вт — Сб 11:00–19:00",
        "tip": "Рядом находится 'Пушкинский уголок' с цитатами"
    },
    {
        "id": 9,
        "name": "🎭 Театр живых кукол 2+ку",
        "desc": "Уникальный частный театр, созданный в 1991 году. Спектакли для взрослых и детей с куклами-марионетками в человеческий рост. Расположен в деревянном доме с резными украшениями. Внутри - музей кукол.",
        "lat": 56.456976,
        "lon": 84.941658,
        "address": "Южный пер., 29",
        "hours": "🕒 Касса: 11:00-19:00, спектакли по расписанию",
        "tip": "Лучше покупать билеты заранее - маленький зал"
    }
]

async def start_command(update: Update, context):
    """Обработчик /start"""
    user = update.effective_user
    
    keyboard = [
        [InlineKeyboardButton("📍 Показать все места (9)", callback_data="page_0")],
        [InlineKeyboardButton("🎲 Случайное место", callback_data="random")],
        [InlineKeyboardButton("🗺️ Как работает маршрут", callback_data="help_route")]
    ]
    
    await update.message.reply_text(
        f"👋 Привет, {user.first_name}!\n\n"
        "Я покажу тебе интересные места Томска.\n\n"
        "🎯 *Как это работает:*\n"
        "1. Выбираешь место из списка\n"
        "2. Нажимаешь 'ПОСТРОИТЬ МАРШРУТ'\n"
        "3. Выбираешь Яндекс.Карты или Google Maps\n"
        "4. Карта открывается с готовым маршрутом от твоего местоположения!\n\n"
        "Выбери действие:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_page(update: Update, context, page=0):
    """Показать страницу с местами"""
    query = update.callback_query
    if query:
        await query.answer()
    
    places_per_page = 4
    start_idx = page * places_per_page
    end_idx = start_idx + places_per_page
    page_places = PLACES[start_idx:end_idx]
    
    keyboard = []
    for place in page_places:
        keyboard.append([InlineKeyboardButton(
            place["name"], 
            callback_data=f"place_{place['id']}"
        )])
    
    nav_buttons = []
    if page > 0:
        nav_buttons.append(InlineKeyboardButton("◀️ Назад", callback_data=f"page_{page-1}"))
    if end_idx < len(PLACES):
        nav_buttons.append(InlineKeyboardButton("Вперед ▶️", callback_data=f"page_{page+1}"))
    
    if nav_buttons:
        keyboard.append(nav_buttons)
    
    keyboard.append([
        InlineKeyboardButton("🎲 Случайное", callback_data="random"),
        InlineKeyboardButton("🏠 Меню", callback_data="menu")
    ])
    
    text = f"🗺️ *Интересные места Томска*\nСтраница {page+1} из {(len(PLACES)-1)//places_per_page + 1}\n\nВыбери место:"
    
    if query:
        await query.edit_message_text(
            text,
            parse_mode='Markdown',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await update.message.reply_text(
            text,
            parse_mode='Markdown',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

async def show_place(update: Update, context):
    """Показать детали места"""
    query = update.callback_query
    await query.answer()
    
    place_id = int(query.data.split("_")[1])
    place = next((p for p in PLACES if p["id"] == place_id), None)
    
    if place:
        keyboard = [
            [InlineKeyboardButton("🗺️ ПОСТРОИТЬ МАРШРУТ", callback_data=f"route_{place_id}")],
            [
                InlineKeyboardButton("📋 К списку", callback_data="page_0"),
                InlineKeyboardButton("🎲 Случайное", callback_data="random"),
                InlineKeyboardButton("🏠 Меню", callback_data="menu")
            ]
        ]
        
        await query.edit_message_text(
            f"*{place['name']}*\n\n"
            f"{place['desc']}\n\n"
            f"📍 *Координаты:* {place['lat']}, {place['lon']}\n\n"
            "Нажми 'ПОСТРОИТЬ МАРШРУТ', чтобы открыть карту с проложенным путем от твоего текущего местоположения!",
            parse_mode='Markdown',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

async def show_route(update: Update, context):
    """Показать маршрут"""
    query = update.callback_query
    await query.answer()
    
    place_id = int(query.data.split("_")[1])
    place = next((p for p in PLACES if p["id"] == place_id), None)
    
    if place:
        yandex_url = f"https://yandex.ru/maps/?mode=routes&rtext=~{place['lat']},{place['lon']}&rtt=pd"
        google_url = f"https://www.google.com/maps/dir/?api=1&destination={place['lat']},{place['lon']}&travelmode=walking"
        
        keyboard = [
            [InlineKeyboardButton("🗺️ Яндекс.Карты", url=yandex_url)],
            [InlineKeyboardButton("🗺️ Google Maps", url=google_url)],
            [
                InlineKeyboardButton("🔙 Назад", callback_data=f"place_{place_id}"),
                InlineKeyboardButton("🏠 Меню", callback_data="menu")
            ]
        ]
        
        await query.edit_message_text(
            f"*Маршрут к {place['name']}*\n\n"
            "Выбери приложение для построения маршрута:\n\n"
            "📍 *Яндекс.Карты* — лучший выбор для России\n"
            "📍 *Google Maps* — международный сервис\n\n"
            "⚠️ *Важно:* Разреши доступ к геолокации в приложении, чтобы оно определило твое местоположение и построило маршрут!",
            parse_mode='Markdown',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

async def random_place(update: Update, context):
    """Случайное место"""
    query = update.callback_query
    await query.answer()
    
    import random
    place = random.choice(PLACES)
    
    keyboard = [
        [InlineKeyboardButton("🗺️ ПОСТРОИТЬ МАРШРУТ", callback_data=f"route_{place['id']}")],
        [
            InlineKeyboardButton("🎲 Еще случайное", callback_data="random"),
            InlineKeyboardButton("🏠 Меню", callback_data="menu")
        ]
    ]
    
    await query.edit_message_text(
        f"🎲 *Случайное место*\n\n"
        f"*{place['name']}*\n\n"
        f"{place['desc']}\n\n"
        f"Хочешь отправиться туда прямо сейчас?",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def main_menu(update: Update, context):
    """Главное меню"""
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("📍 Показать все места (9)", callback_data="page_0")],
        [InlineKeyboardButton("🎲 Случайное место", callback_data="random")],
        [InlineKeyboardButton("❓ Помощь", callback_data="help")]
    ]
    
    await query.edit_message_text(
        "🏠 *Главное меню*\n\nВыбери действие:",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_help(update: Update, context):
    """Показать помощь"""
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("🗺️ Пример маршрута", callback_data="help_route")],
        [InlineKeyboardButton("🏠 В меню", callback_data="menu")]
    ]
    
    await query.edit_message_text(
        "❓ *Помощь по боту*\n\n"
        "🎯 *Как пользоваться:*\n"
        "1. Выбери 'Показать все места'\n"
        "2. Листай список кнопками Вперед/Назад\n"
        "3. Нажми на понравившееся место\n"
        "4. Нажми 'ПОСТРОИТЬ МАРШРУТ'\n"
        "5. Выбери Яндекс.Карты или Google Maps\n"
        "6. Карта откроется с готовым маршрутом!\n\n"
        "📍 Маршрут строится от твоего текущего местоположения автоматически!",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_route_help(update: Update, context):
    """Помощь по маршруту"""
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("🏠 В меню", callback_data="menu")],
        [InlineKeyboardButton("❓ Общая помощь", callback_data="help")]
    ]
    
    await query.edit_message_text(
        "🗺️ *Как работает маршрут:*\n\n"
        "1. Ты нажимаешь 'ПОСТРОИТЬ МАРШРУТ'\n"
        "2. Выбираешь Яндекс.Карты или Google Maps\n"
        "3. Приложение карт открывается на твоем телефоне\n"
        "4. *Автоматически* определяется твое текущее местоположение\n"
        "5. *Автоматически* строится маршрут до выбранного места\n"
        "6. Ты видишь готовый путь на карте!\n\n"
        "⚠️ *Важно:* Разреши доступ к геолокации в приложении карт!",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def handle_button(update: Update, context):
    """Обработчик всех кнопок"""
    query = update.callback_query
    data = query.data
    
    if data.startswith("page_"):
        page = int(data.split("_")[1])
        await show_page(update, context, page)
    
    elif data.startswith("place_"):
        await show_place(update, context)
    
    elif data.startswith("route_"):
        await show_route(update, context)
    
    elif data == "random":
        await random_place(update, context)
    
    elif data == "menu":
        await main_menu(update, context)
    
    elif data == "help":
        await show_help(update, context)
    
    elif data == "help_route":
        await show_route_help(update, context)

async def help_command(update: Update, context):
    """Команда /help"""
    await update.message.reply_text(
        "📱 *Команды бота:*\n\n"
        "/start - Начать работу с ботом\n"
        "/help - Эта справка\n\n"
        "Бот показывает 10 интересных мест Томска и строит маршрут от твоего местоположения!",
        parse_mode='Markdown'
    )

def main():
    """Главная функция"""
    
    try:
        app = Application.builder().token(BOT_TOKEN).build()
        
        app.add_handler(CommandHandler("start", start_command))
        app.add_handler(CommandHandler("help", help_command))
        app.add_handler(CallbackQueryHandler(handle_button))
        
        print("Бот запущен")
        print("Откройте Telegram и напишите /start")
        print("Для остановки нажмите Ctrl+C")
        
        app.run_polling()
        
    except Exception as e:
        print(f"Ошибка запуска")
        input("\nНажмите Enter для выхода...")

if __name__ == "__main__":
    main()
