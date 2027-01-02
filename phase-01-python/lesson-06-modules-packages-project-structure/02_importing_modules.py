import math

from datetime import datetime

from random import randint

import json as json_module


# Importing a module
print("Square root:", math.sqrt(64))


# Importing a specific class
current_time = datetime.now()

print("Current time:", current_time)


# Importing a specific function
random_number = randint(1, 100)

print("Random number:", random_number)


# Importing with alias
data = {
    "model": "mock-model",
    "tokens": 1500
}

json_string = json_module.dumps(data, indent=4)

print(json_string)