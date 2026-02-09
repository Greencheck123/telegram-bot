import os
import telebot
from telebot import types

# ========== ЗАМЕНИТЕ ЭТУ СТРОЧКУ ==========
TOKEN = "8203996109:AAHVSimBfa3d9KwECKkSKZpnYbK91xid5OU"  # ← ВАЖНО! Замените на свой токен
# ==========================================

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'начать'])
def send_contact(message):
    # Получаем информацию о пользователе
    user = message.from_user
    user_name = user.first_name

    # Создаем клавиатуру с кнопкой для номера
    keyboard = types.ReplyKeyboardMarkup(
        row_width=1,
        resize_keyboard=True,
        one_time_keyboard=True
    )

    # Кнопка "Отправить номер телефона"
    button_phone = types.KeyboardButton(
        text="📱 Отправить номер телефона",
        request_contact=True  # Это делает кнопку для отправки контакта
    )
    keyboard.add(button_phone)

    # Отправляем сообщение с кнопкой
    bot.send_message(
        message.chat.id,
        f"👋 Привет, {user_name}!\n\n"
        "Нажмите кнопку ниже, чтобы поделиться своим номером телефона:",
        reply_markup=keyboard
    )
    print(f"Пользователь {user_name} нажал /start")


@bot.message_handler(content_types=['contact'])
def handle_received_contact(message):
    """Обрабатываем полученный контакт"""

    contact = message.contact
    user = message.from_user

    # Выводим информацию в консоль (для вас)
    print("=" * 40)
    print("📞 ПОЛУЧЕН НОМЕР ТЕЛЕФОНА!")
    print(f"От: {user.first_name} (@{user.username})")
    print(f"Номер: {contact.phone_number}")
    print(f"Имя в контактах: {contact.first_name}")
    print("=" * 40)

    # Отправляем благодарность пользователю
    bot.send_message(
        message.chat.id,
        f"✅ Спасибо, {user.first_name}!\n"
        f"Ваш номер получен: {contact.phone_number}\n\n"
        "Теперь вы можете удалить этот контакт из чата.",
        reply_markup=types.ReplyKeyboardRemove()  # Убираем кнопку
    )


@bot.message_handler(func=lambda message: True)
def handle_other_messages(message):
    """Обрабатываем все остальные сообщения"""
    if message.text:
        bot.send_message(
            message.chat.id,
            "Я умею только принимать номера телефонов.\n"
            "Напишите /start чтобы начать."
        )


# Запускаем бота
print("🤖 Бот запущен...")
print("Нажмите Ctrl+C чтобы остановить")
bot.polling(none_stop=True)