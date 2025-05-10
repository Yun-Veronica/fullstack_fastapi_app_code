import asyncio
import json
import os
import logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram import F
from aiogram.filters import Command
from kunapipy.kundelik import kundelik
from datetime import datetime, timedelta

# Load environment variables from the .env file
load_dotenv()

# Get the bot token from the environment variable
API_TOKEN = os.getenv('TELEGRAM_BOT_API_TOKEN')

# File for saving user credentials
USER_CREDENTIALS_FILE = 'data.json'

# Set up basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Initialize bot and dispatcher globally
bot = Bot(token=API_TOKEN)

dp = Dispatcher()


class UserCredentials:
    """Class to manage user credentials stored in a file."""

    def __init__(self, file_path=USER_CREDENTIALS_FILE):
        self.file_path = file_path

    def load_data(self):
        """Load user data from the credentials file."""
        try:
            with open(self.file_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            return {}

    def save_data(self, data):
        """Save data to the credentials file."""
        with open(self.file_path, 'w') as file:
            json.dump(data, file, indent=4)

    def get_user_credentials(self, user_id):
        """Get user login and password from the credentials file."""
        credentials = self.load_data()
        user_credentials = credentials.get(str(user_id))
        if user_credentials:
            return user_credentials['login'], user_credentials['password']
        return None, None

    def save_user_credentials(self, user_id, login, password):
        """Save user login and password to the credentials file."""
        data = self.load_data()
        data[str(user_id)] = {"login": login, "password": password, "schools": []}
        self.save_data(data)

    def change_user_data(self, user_id, kwargs):
        """Change data of user to the credentials file."""
        data = self.load_data()
        data[str(user_id)] += {**kwargs}
        self.save_data(data)


class KundelikAPI:
    """Class to interact with the Kundelik API."""

    def __init__(self, login, password):
        self.api = kundelik.KunAPI(login=login, password=password)

    def get_schools(self):
        """Get the list of schools."""
        return self.api.get_schools()

    def get_edu_groups(self):
        """Get the educational groups of the user."""
        return self.api.get_edu_groups()

    def parse_homework(self, json_data):
        # Create a dictionary of subjects by their id for quick lookup
        subjects = {subject['id']: subject['name'] for subject in json_data['subjects']}

        result = []

        # Iterate through the works in the JSON and match them with the subjectId
        for work in json_data['works']:
            subject_name = subjects.get(work['subjectId'])
            homework_text = work['text']

            # print(subjects.get(work['targetDate']))  # -what

            # Check if the homework text length is less than 2
            if len(homework_text) < 2:
                homework_text = "Нет дз"

            # Add the subject and homework to the result list
            if subject_name:
                result.append({'subject': subject_name, 'homework': homework_text})

        return result

    def get_homework_for_day(self, date):
        """Get homework for a specific day."""
        combined_result = ""

        for i in self.api.get_schools():
            data = self.api.get_school_homework(i, date, date)
            tasks = self.parse_homework(data)
            for task in tasks:
                combined_result += f"\t{task.get('subject')}:\n\t{task.get('homework')}\n\n"

        return combined_result

    def get_info(self):
        """Get user's information."""
        return self.api.get_info()


# Function to send the welcome message when the bot is started
async def send_welcome(message: types.Message):
    """Send the welcome message when the bot is started."""
    await message.reply("Привет! Для работы с ботом (получение оценок и домашнего задания), "
                        "пожалуйста, введите ваш логин и пароль через команду: /login")


# Function to handle the login command and save the credentials
async def handle_login(message: types.Message, user_credentials: UserCredentials):
    """Handle the login command and save the credentials."""
    if ':' in message.text:
        login, password = message.text.split(':', 1)
        user_id = str(message.from_user.id)
        user_credentials.save_user_credentials(user_id, login, password)
        await message.reply(f"Login and password saved for user {message.from_user.username}.")
    else:
        await message.reply("Please provide your login and password in the format 'login : password'.")


# Function to handle the command to get homework for today
async def handle_get_homework(message: types.Message, user_credentials: UserCredentials, date):
    """Handle the command to get homework for today."""
    user_id = message.from_user.id
    login, password = user_credentials.get_user_credentials(user_id)

    if login and password:
        kundelik_api = KundelikAPI(login, password)
        homework = kundelik_api.get_homework_for_day(date.date())
        if len(homework)<1:
            homework="Нет домашних заданий"
        await message.reply(f"{str(date.date())}:\n" + homework)
    else:
        await message.reply("Please log in first using the /login command.")


# Function to handle all unhandled messages
async def handle_all_messages(message: types.Message):
    """Handle all unhandled messages."""
    logger.info(f"Unhandled message received: {message.text}")
    await message.reply("I didn't understand that. Please use the correct commands. Try /start for help!")


# Registering command handlers with decorators
@dp.message(Command('start'))
async def command_start(message: types.Message):
    logger.info("Start command received")

    await send_welcome(message)


@dp.message(Command('login'))
async def command_login(message: types.Message):
    user_credentials = UserCredentials()
    await handle_login(message, user_credentials)


@dp.message(Command('get_hw_for_today'))
async def command_homework_today(message: types.Message):
    user_credentials = UserCredentials()
    today = datetime.today()
    await handle_get_homework(message, user_credentials, today)


@dp.message(Command('get_hw_for_tomorrow'))
async def command_homework_tomorrow(message: types.Message):
    user_credentials = UserCredentials()
    tomorrow = datetime.today() + timedelta(1)
    await handle_get_homework(message, user_credentials, tomorrow)


@dp.message()
async def command_default(message: types.Message):
    await handle_all_messages(message)


# Function to run the bot
async def run():
    """Run the bot."""
    await dp.start_polling(bot, skip_updates=False)


# Main function to start the bot
if __name__ == '__main__':
    asyncio.run(run())  # Run the bot with asyncio

# marks schedule hw

# исправить логин и добавление пароля


