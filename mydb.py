import json

class Database:
    def add_data(self, name, email, password):
        try:
            with open('db.json', 'r') as file:
                data = json.load(file)
        except FileNotFoundError:
            data = []

        if email in data:
            return 0
        else:
            data[email] = [name, password]
            with open('db.json', 'w') as file:
                json.dump(data, file)
            return 1
        
    def validate_user(self, email, password):
        try:
            with open('db.json', 'r') as file:
                data = json.load(file)
        except FileNotFoundError:
            return 0

        if email in data and data[email][1] == password:
            return 1
        else:
            return 0