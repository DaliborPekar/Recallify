from questions import load_questions
questions = load_questions()
import random
import json

# TRYING TO LOAD THE RATINGS

try:
    with open("ratings.json") as f:
        ratings = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    ratings = {}

# ADD QUESTIONS

def add_questions():
    while True:
        question = input("Enter question (or leave empty to stop): ").strip()
        if len(question) == 0:
            break
        answer = input("Enter answer: ").strip()
        with open("questions.txt", "a") as f:
            f.write(question + " | " + answer + "\n")
        print("Question added!")  
    
# STUDY MODE
    
def study_mode(questions, ratings):
    if len(questions) == 0:
        print("No questions available! Add some first.")
        return
    while True:
        for q in questions:
            while True:
                print(q)
                input("Press Enter to show answer...")
                print("Answer:", questions[q])
                if input("Revind (y/n)?").lower() !="y":
                    break

            while True:
                r = input("Rate: (e/m/h) ").lower()
                if r in ["e", "m", "h"]:
                    break
            ratings[q] = r
        with open("ratings.json", "w") as f:
            json.dump(ratings, f)
        if (input("Restart? (y/n)")).lower()=="n":
            break
        
# RECALL MODE

def recall_mode(questions, ratings):
    if len(questions) == 0:
        print("No questions available! Add some first.")
        return
    
    while True:
        weighted = []
        for q in questions:
            r = ratings.get(q, "m")
            if r == "h":
                weighted.extend([q] * 3)
            elif r == "m":
                weighted.extend([q] * 2)
            elif r == "e":
                weighted.append(q)

        random.shuffle(weighted)
        last_q = None
        for i in range(len(questions)):
            choices = []
            for item in weighted:
                if item != last_q:
                    choices.append(item)
            if len(choices) == 0:
                choices = weighted
            q = random.choice(choices)
            while True:
                print(q)
                input("Press Enter to show answer...")
                print("Answer:", questions[q])
                if input("Revind (y/n)?").lower() !="y":
                    break
            while True:
                r = input("Rate: (e/m/h) ").lower()
                if r in ["e", "m", "h"]:
                    break
            ratings[q] = r
            last_q = q
        with open("ratings.json", "w") as f:
            json.dump(ratings, f)
        if (input("Restart? (y/n)")).lower()=="n":
            break

def hard_mode(questions,ratings):
    while True:
        any_hard = False
        for q in questions:
            if ratings.get(q) != "h":
                continue
            any_hard = True
                
        
            while True:
                print(q)
                input("Press Enter to show answer...")
                print("Answer:", questions[q])
                if input("Revind (y/n)?").lower() !="y":
                    break

            while True:
                r = input("Rate: (e/m/h) ").lower()
                if r in ["e", "m", "h"]:
                    break
            ratings[q] = r
        if any_hard == False:
            print("No hard questions! ")
            return
        with open("ratings.json", "w") as f:
            json.dump(ratings, f)
        if (input("Restart? (y/n)")).lower()=="n":
            break

def show_stats(questions, ratings):
    if len(questions) == 0:
        print("No questions available! Add some first.")
        return
    total = len(questions)
    
    easy = 0
    medium = 0
    hard = 0
    
    for q in questions:
        r = ratings.get(q, "m")
        if r == "h":
            hard +=1
        elif r == "m":
            medium +=1
        elif r == "e":
            easy +=1
    print("\n--- Stats ---")
    print(f"Total questions: {total}")
    print(f"Easy: {easy} ({easy/total*100:.1f}%)")
    print(f"Medium: {medium} ({medium/total*100:.1f}%)")
    print(f"Hard: {hard} ({hard/total*100:.1f}%)")

# SESSION SELECTION

print("Starting session... Press Enter to begin")
input()

while True:
    mode = input("Choose mode: (s)tudy / (r)ecall / (h)ard / (a)dd questions / (t)stats / (q)uit ").lower()
    
    if mode == "q":
        print("Goodbye!")
        break

    elif mode =="a":
        add_questions()
        questions = load_questions()
    
    elif mode =="t":
        show_stats(questions, ratings)
    
    elif mode == "s":
        study_mode(questions, ratings)

    elif mode == "r":
        recall_mode(questions, ratings)
    
    elif mode == "h":
        hard_mode(questions, ratings)
        
    else:
        print("Invalid option")
        
# SAVING THE RATINGS    

with open("ratings.json", "w") as f:
    json.dump(ratings, f)