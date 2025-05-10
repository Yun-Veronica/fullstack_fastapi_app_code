import json
import os
import logging
import boto3
import requests
import asyncio
from datetime import datetime, timedelta
from kunapipy.kundelik import kundelik

# AWS Environment Variables (Set inside AWS Lambda)
API_TOKEN = os.environ.get("TELEGRAM_BOT_API_TOKEN")
DYNAMODB_TABLE = os.environ.get("DYNAMODB_TABLE")
AWS_REGION = os.environ.get("AWS_REGION")

# AWS Clients
dynamodb = boto3.resource('dynamodb', region_name=AWS_REGION)
table = dynamodb.Table(DYNAMODB_TABLE)

# Logging Configuration
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)


# User Data Manager (DynamoDB)
class UserDataManager:
    """Handles user login state & credentials using DynamoDB."""

    def __init__(self):
        self.table = table

    def get_user(self, user_id):
        """Fetch user credentials and state in one read operation."""
        response = self.table.get_item(Key={'user_id': str(user_id)})
        return response.get('Item', {})

    def update_user(self, user_id, login=None, password=None, current_user_state=None):
        """Update user credentials or login state in DynamoDB."""
        update_expr = []
        expr_attr_vals = {}

        if login and password:
            update_expr.append("credentials = :cred")
            expr_attr_vals[":cred"] = {"login": login, "password": password}

            update_expr.append("current_user_state = :state")
            expr_attr_vals[":state"] = current_user_state

        if current_user_state is not None:
            update_expr.append("current_user_state = :state")
            expr_attr_vals[":state"] = current_user_state

        if update_expr:
            self.table.update_item(
                Key={'user_id': str(user_id)},
                UpdateExpression="SET " + ", ".join(update_expr),
                ExpressionAttributeValues=expr_attr_vals
            )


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


user_data = UserDataManager()  # Initialize UserDataManager


def lambda_handler(event, context):
    """AWS Lambda function to handle Telegram updates via API Gateway."""

    try:
        # Parse incoming request (from API Gateway)
        body = json.loads(event['body'])
        message = body.get('message', {})
        text = message.get('text', '')
        chat_id = message.get('chat', {}).get('id')

        # Check if it's a command
        if text.startswith('/login'):
            return handle_login(chat_id)
        elif ":" in text:
            return process_credentials(chat_id, text)
        elif text.startswith('/get_hw_for_today'):
            return fetch_and_send_homework(chat_id)
        elif text.startswith('/get_hw_for_tomorrow'):
            return fetch_and_send_homework(chat_id, days_ahead=1)
        else:
            return send_message(chat_id, "Я вас не понял. Используйте /login для входа.")

    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return {"statusCode": 500, "body": "Internal Server Error"}


def handle_login(chat_id):
    """Start login process and store login state in DynamoDB."""
    user_data.update_user(chat_id, current_user_state="waiting_for_credentials")
    return send_message(chat_id, "📌 Отправьте ваши учетные данные в формате: логин:пароль")


def process_credentials(chat_id, text):
    """Check if user is entering login credentials & save them in DynamoDB."""
    user = user_data.get_user(chat_id)

    # If user is NOT in login state, ignore
    if user.get("current_user_state") != "waiting_for_credentials":
        return send_message(chat_id, "Вы не в режиме входа. Используйте команду /login.")

    # Validate login format
    if ":" not in text:
        return send_message(chat_id, "❌ Неверный формат! Отправьте данные в формате: логин:пароль")

    # Extract credentials
    login, password = text.split(":", 1)

    # Save credentials & clear login state
    user_data.update_user(chat_id, login.strip(), password.strip(), current_user_state=None)

    return send_message(chat_id, "✅ Учетные данные сохранены!")


def fetch_and_send_homework(chat_id, days_ahead=0):
    """Fetch and send homework for today or tomorrow."""
    user = user_data.get_user(chat_id)
    credentials = user.get("credentials")

    if credentials:
        login, password = credentials["login"], credentials["password"]

        # Get the correct date (today or tomorrow)
        target_date = datetime.today() + timedelta(days=days_ahead, hours=6)

        try:
            #  Use the new KundelikAPI class
            kundelik_api = KundelikAPI(login, password)
            homework = kundelik_api.get_homework_for_day(target_date.date())

            return send_message(chat_id, f"📅 Домашнее задание на {target_date.date()}:\n\n{homework}")
        except Exception as e:
            return send_message(chat_id, f"❌ Ошибка при получении данных Kundelik: {str(e)}")

    else:
        return send_message(chat_id, "Сначала войдите в систему, используя команду /login.")


def send_message(chat_id, text):
    """Send message to Telegram chat."""
    url = f"https://api.telegram.org/bot{API_TOKEN}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, json=payload)
    return {"statusCode": 200, "body": "Message sent!"}
