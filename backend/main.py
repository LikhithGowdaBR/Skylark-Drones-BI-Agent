from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import os

from dotenv import load_dotenv

from monday import get_board_data
from cleaner import clean_records
from ai_agent import generate_answer


load_dotenv()


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():

    return {
        "message":"Skylark BI Agent Running"
    }



@app.get("/deals")
def deals():

    board_id = os.getenv(
        "DEALS_BOARD_ID"
    )

    data = get_board_data(board_id)

    return data



@app.get("/workorders")
def workorders():

    board_id = os.getenv(
        "WORK_ORDERS_BOARD_ID"
    )

    data = get_board_data(board_id)

    return data



@app.get("/ask")
def ask(question:str):


    deals = get_board_data(
        os.getenv("DEALS_BOARD_ID")
    )


    orders = get_board_data(
        os.getenv("WORK_ORDERS_BOARD_ID")
    )


    business_data = {

        "Deals": deals,

        "Work Orders": orders

    }


    answer = generate_answer(
        question,
        business_data
    )


    return {

        "answer": answer

    }