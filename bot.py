import sys
try:
    import telebot
except ModuleNotFoundError:
    print("Missing dependency: 'telebot' module not found. Please install requirements (pip install -r requirements.txt) and redeploy.")
    raise

import logging
import os
import db
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# API_TOKEN = "8200613008:AAEKTfJOw8aOZvzx3cYBAQ8c2VeIdwJ-8vo"
API_TOKEN = os.environ.get("BOT_TOKEN")


# Fail-fast if token missing so platform logs show a clear error instead of
# failing deep inside the Telegram API.
if not API_TOKEN:
    telebot.logger.error("BOT_TOKEN environment variable not found. Exiting.")
    print("Error: BOT_TOKEN environment variable not set. Set it and restart.")
    sys.exit(1)

# Enable debug logging
telebot.logger.setLevel(logging.DEBUG)

bot = telebot.TeleBot(API_TOKEN)

# Path to store exams
# EXAM_DIR = "data/semester1"  # Make sure this folder exists
COURSES = ["Global Trend", "English", "Economics",
           "Social anthropology", "Enterpreneurship", "Emerging Technology", "Moral and Civics"]

# Step 1: /start
user_sessions = {}


@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    if user_id not in user_sessions:
        user_sessions[user_id] = "semester_select"
    bot.reply_to(message, "Hello! Welcome to your Exam Sheets Bot.")
    show_semester_menu(message.chat.id)


def show_semester_menu(chat_id):
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add(KeyboardButton("Semester 1"), KeyboardButton("Semester 2"))
    bot.send_message(chat_id, "Select a semester:", reply_markup=markup)

# Step 2: Semester selection


def show_course_menu(chat_id):
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    for course in COURSES:
        markup.add(KeyboardButton(course))
    bot.send_message(chat_id, "Select a course:", reply_markup=markup)


@bot.message_handler(func=lambda message: (getattr(message, 'text', None) is not None and message.text not in COURSES))
def handle_all_messages(message):
    user_id = message.from_user.id
    if user_id not in user_sessions:
        # first time interacting → show semester menu
        user_sessions[user_id] = "semester_select"
        show_semester_menu(message.chat.id)
    else:
        # handle normal flow
        if message.text in ["Semester 1", "Semester 2"]:
            user_sessions[user_id] = {
                "step": "course_select", "semester": message.text}
            show_course_menu(message.chat.id)

        elif message.text in ["Upload Exam", "Back to Courses"]:
            handle_next_step(message)

# Step 3: Course selection


@bot.message_handler(func=lambda message: user_sessions.get(message.from_user.id, {}).get("step") == "course_select")
def course_selected(message):
    user_id = message.from_user.id
    session = user_sessions.get(user_id, {})
    semester = session.get("semester")
    text = (message.text or "").strip()

    # Exact match first
    if text in COURSES:
        course = text
    else:
        # Try a fuzzy match for common misspellings
        import difflib
        matches = difflib.get_close_matches(text, COURSES, n=1, cutoff=0.6)
        if matches:
            course = matches[0]
            bot.send_message(
                message.chat.id, f"Interpreting '{text}' as '{course}'.")
        else:
            bot.send_message(
                message.chat.id, "Course not recognized. Please use the keyboard buttons.")
            return

    files = db.get_files(semester, course)

    if files:
        bot.send_message(
            message.chat.id, f"Here are the exam sheets for {course}:")
        for f in files:
            url = f.get('file_url')
            name = f.get('file_name', 'file')

            # Basic validation: skip placeholder or clearly invalid urls
            if not url or not isinstance(url, str) or not url.startswith(('http://', 'https://')):
                bot.send_message(
                    message.chat.id, f"Skipping invalid file entry: {name}")
                continue

            try:
                bot.send_document(message.chat.id, url, caption=name)
            except Exception as e:
                telebot.logger.exception(
                    "Failed to send document %s: %s", name, e)
                bot.send_message(
                    message.chat.id, f"Could not send '{name}' (invalid or inaccessible file).")
    else:
        bot.send_message(
            message.chat.id, f"No exam sheets found for {course} yet.")

    markup = ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    markup.add(KeyboardButton("Upload Exam"),
               KeyboardButton("Back to Courses"))
    bot.send_message(
        message.chat.id, "What do you want to do next?", reply_markup=markup)

    user_sessions[user_id] = {"step": "upload_or_back",
                              "course": course, "semester": semester}

# Step 4: Handle Upload or Back


@bot.message_handler(func=lambda message: message.text in ["Upload Exam", "Back to Courses"])
def handle_next_step(message):
    user_id = message.from_user.id
    session = user_sessions.get(user_id, {})
    semester = session.get("semester")

    if message.text == "Upload Exam":
        msg = bot.send_message(
            message.chat.id, "Please send the exam file now (PDF, JPG, etc.)")
        bot.register_next_step_handler(msg, handle_file_upload)
    elif message.text == "Back to Courses":
        # Restore the user's flow to course selection so the next course
        # message is handled by the `course_selected` handler.
        user_sessions[user_id] = {
            "step": "course_select", "semester": semester}
        show_course_menu(message.chat.id)

# Step 5: Save uploaded file


def upload_to_cloud(document):
    """
    Uploads a document to your cloud storage (Google Drive, S3, etc.).
    Returns the public URL of the uploaded file.
    """
    file_info = bot.get_file(document.file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    temp_path = document.file_name
    with open(temp_path, 'wb') as f:
        f.write(downloaded_file)

    # TODO: Replace this with actual upload code
    file_url = "https://example.com/path/to/" + document.file_name

    os.remove(temp_path)
    return file_url


def handle_file_upload(message):
    user_id = message.from_user.id
    course = user_sessions[user_id]["course"]
    semester = user_sessions[user_id]["semester"]

    if message.document:
        # Upload to cloud
        file_url = upload_to_cloud(message.document)

        # Save info to DB
        import db
        db.add_file(semester, course, message.document.file_name, file_url)

        bot.reply_to(message, f"File saved successfully in {course}!")
    else:
        bot.reply_to(
            message, "No file detected. Please send a valid document.")


@bot.message_handler(commands=['debug'])
def debug_info(message):
    """Return a short debug summary about session and available files."""
    user_id = message.from_user.id
    session = user_sessions.get(user_id, {})
    counts = {course: len(db.get_files("Semester 1", course)) +
              len(db.get_files("Semester 2", course)) for course in COURSES}
    bot.send_message(
        message.chat.id, f"Session: {session}\nFile counts: {counts}")


print("Bot is running...")
try:
    bot.polling(none_stop=True)
except Exception as e:
    telebot.logger.exception("Bot polling stopped with exception: %s", e)
    raise
