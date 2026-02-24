

import datetime
import random


def getBirthdays(numberOfBirthdays):
    birthdays = []
    for i in range(numberOfBirthdays):
        startOfYear = datetime.date(2001, 1, 1)
        randomNumberOfDays = datetime.timedelta(random.randint(0, 364))
        birthday = startOfYear + randomNumberOfDays
        birthdays.append(birthday)
        return birthdays
    

def getMatch(birthdays):
    if len(birthdays) == len(set(birthdays)):
        return None

    for a, birthdayA in enumerate(birthdays):
        for birthdayB in birthdays[a + 1:]:
            if birthdayA == birthdayB:
                return birthdayA


print('''This is a paradox which shows that in a group of N people,
the odds that two of them have matching birthdays is surprisingly large.''')

MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')

while True:
    print('How many birthdays should I generate? (Max 100)')
    response = input('> ')

    if response.isdecimal() and (0 < int(response) <= 100):
        numBDays = int(response)
        break

print("Here are", numBDays, "birthdays:")
birthdays = getBirthdays(numBDays)

for birthday in birthdays:
    monthName = MONTHS[birthday.month - 1]
    print(f"{monthName} {birthday.day}")

match = getMatch(birthdays)

print()
if match:
    monthName = MONTHS[match.month - 1]
    print("Multiple people have a birthday on", f"{monthName} {match.day}")
else:
    print("There are no matching birthdays.")

print()
print("Generating", numBDays, "random birthdays 100,000 times...")

simMatch = 0
for i in range(100_000):
    birthdays = getBirthdays(numBDays)
    if getMatch(birthdays):
        simMatch += 1

probability = round(simMatch / 100_000 * 100, 2)

print("Out of 100,000 simulations, there was a match", simMatch, "times.")
print("Probability:", probability, "%")

