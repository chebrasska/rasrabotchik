
import datetime
import json
import os

def format_output(data):
 
    border = "─" * (len(str(data)) + 4)
    return f


def validate_input(user_input):

    if user_input is None:
        return False
    if not isinstance(user_input, str):
        user_input = str(user_input)
    return user_input.strip() != ""

def get_timestamp():

    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

def read_json_file(filename):

    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None

def write_json_file(filename, data):
 
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
