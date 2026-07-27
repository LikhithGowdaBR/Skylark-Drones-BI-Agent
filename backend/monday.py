import os
import requests
from dotenv import load_dotenv

load_dotenv()

MONDAY_API_URL = "https://api.monday.com/v2"

MONDAY_API_KEY = os.getenv("MONDAY_API_KEY")


def get_board_data(board_id):

    query = """
    query ($board_id: [ID!]) {
        boards(ids: $board_id) {
            name
            items_page {
                items {
                    name
                    column_values {
                        text
                    }
                }
            }
        }
    }
    """

    headers = {
        "Authorization": MONDAY_API_KEY,
        "Content-Type": "application/json"
    }

    variables = {
        "board_id": board_id
    }

    response = requests.post(
        MONDAY_API_URL,
        json={
            "query": query,
            "variables": variables
        },
        headers=headers
    )

    return response.json()