#!/usr/bin/env python3
"""Bird Call Quiz - learn to recognise common birds by their calls.

Take a quiz on bird calls, or browse the call library to study first.
"""

BIRDS = [
    {"name": "Common Cuckoo", "call": "Two clear notes: 'cu-koo, cu-koo'",
     "habitat": "Woodland and meadows", "size": "33 cm",
     "tip": "Only the male sings the famous two-note call, in spring."},
    {"name": "Nightingale", "call": "Rich, powerful warbling with long trills",
     "habitat": "Dense scrub and thickets", "size": "16 cm",
     "tip": "Sings at night as well as by day - one of the loudest small birds."},
    {"name": "European Robin", "call": "Sweet, warbling song with short pauses",
     "habitat": "Gardens and parks", "size": "14 cm",
     "tip": "Robins sing all year round, even in winter."},
    {"name": "Blackbird", "call": "Flute-like, mellow phrases ending in a squeak",
     "habitat": "Gardens and woodland", "size": "25 cm",
     "tip": "Often the first bird to sing at dawn and the last at dusk."},
    {"name": "House Sparrow", "call": "Cheerful chirping: 'chirrup, chirrup'",
     "habitat": "Towns and farms", "size": "15 cm",
     "tip": "Males chirp loudly from rooftops to defend their territory."},
    {"name": "Tawny Owl", "call": "A trembling hoot: 'hoo... hoo-hoo-hoo'",
     "habitat": "Woodland", "size": "38 cm",
     "tip": "The classic owl call heard in films is the tawny owl."},
    {"name": "Wood Pigeon", "call": "Soft five-note coo: 'coo-COO-coo, coo-coo'",
     "habitat": "Gardens and fields", "size": "40 cm",
     "tip": "Its cooing has a steady, sleepy rhythm."},
    {"name": "Great Tit", "call": "Loud two-note 'teacher-teacher' whistle",
     "habitat": "Gardens and woodland", "size": "14 cm",
     "tip": "Great tits have many call variations - over 30 recorded."},
]

import random


def show_library():
    print("\n--- Bird Call Library ---")
    for b in BIRDS:
        print(f"\n{b['name']} ({b['size']}) - {b['habitat']}")
        print(f"  Call: {b['call']}")
        print(f"  Tip: {b['tip']}")


def quiz(num_questions=5):
    questions = random.sample(BIRDS, min(num_questions, len(BIRDS)))
    score = 0
    for i, bird in enumerate(questions, 1):
        others = random.sample([b for b in BIRDS if b != bird], 3)
        options = others + [bird]
        random.shuffle(options)
        print(f"\nQ{i}: Which bird makes this call?")
        print(f"    \"{bird['call']}\"")
        for j, opt in enumerate(options, 1):
            print(f"    {j}. {opt['name']}")
        try:
            answer = int(input("Your answer (1-4): ").strip())
        except ValueError:
            print("Not a number - counted as wrong.")
            answer = -1
        if 1 <= answer <= 4 and options[answer - 1] == bird:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong - it was the {bird['name']}.")
            print(f"  Tip: {bird['tip']}")
    print(f"\nYour score: {score}/{len(questions)}")
    if score == len(questions):
        print("Perfect! You know your bird calls.")
    elif score >= len(questions) // 2:
        print("Good ear! Keep listening.")
    else:
        print("Have a listen to the library first, then try again.")


def main():
    print("=== Bird Call Quiz ===")
    print("Learn to recognise birds by their songs and calls.")
    while True:
        print("\n1. Take the quiz")
        print("2. Browse the call library")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            quiz()
        elif choice == "2":
            show_library()
        elif choice == "0":
            print("Happy birdwatching!")
            break
        else:
            print("Invalid choice - try 1, 2 or 0.")


if __name__ == "__main__":
    main()
