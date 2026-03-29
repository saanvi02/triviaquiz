import requests

url = "https://opentdb.com/api.php?amount=5&type=multiple"

response = requests.get(url)

if response.status_code == 200:
    trivia = response.json()

    points = 0

    for i, questions in enumerate(trivia["results"]):

        print(f"Question{i + 1}:{questions['question']}")

        options = questions['incorrect_answers'] + [questions['correct_answer']]

        for j, option in enumerate(options):

            print(f"{j+1}.{option}")

        answer = input("Your answer")

        if options[int(answer) - 1] == questions['correct_answer']:

            print("Correct!")

            points+=1

        else:

            print("Wrong")

    print(f"Your final score:{points}/{len(trivia['results'])}")

else:
    print("Failed to retrieve data")
