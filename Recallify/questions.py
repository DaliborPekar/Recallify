def load_questions():
    try:
        with open("questions.txt",encoding="utf-8") as f:
            temp = f.read()
            temp = temp.splitlines()
    except FileNotFoundError:
        open("questions.txt", "w").close()
        return {}
        
    questions = {}
    for line in temp:
        if "|" not in line:
            continue
        parts = line.split("|", 1)
        q = parts[0].strip()
        a = parts[1].strip()
        if q:
            questions[q] = a
    return questions

   
    
      
       
      