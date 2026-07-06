import random

# ============================================================
# THINKCODE: STEM Intelligence Quiz
# Created by: Kyan Ong
# Purpose:
# A Python quiz that tests computational thinking, STEM logic,
# debugging, robotics, AI ethics and engineering problem-solving.
# ============================================================

questions = [
    # ---------------- EASY QUESTIONS ----------------
    {
        "topic": "Python Logic",
        "difficulty": "easy",
        "question": "What will this code print?\n\nx = 3\nprint(x + 2)",
        "options": ["A. 2", "B. 3", "C. 5", "D. 32"],
        "answer": "C",
        "hint": "The + symbol adds numbers when both values are integers.",
        "explanation": "x is 3. 3 + 2 equals 5, so the program prints 5."
    },
    {
        "topic": "Python Logic",
        "difficulty": "easy",
        "question": "Which Python data type is best for storing a list of quiz scores?",
        "options": ["A. string", "B. list", "C. boolean", "D. integer"],
        "answer": "B",
        "hint": "You need something that can store multiple values.",
        "explanation": "A list can store many values, such as [8, 9, 10]."
    },
    {
        "topic": "Algorithms",
        "difficulty": "easy",
        "question": "What is an algorithm?",
        "options": ["A. A computer program", "B. A step-by-step method to solve a problem", "C. A set of random instructions", "D. A hardware component"],
        "answer": "B",
        "hint": "Think of a recipe or instructions.",
        "explanation": "An algorithm is a clear sequence of steps used to solve a problem."
    },
    {
        "topic": "Robotics",
        "difficulty": "easy",
        "question": "Which component helps a robot detect light?",
        "options": ["A. Ultrasonic sensor", "B. Light sensor", "C. Servo motor", "D. Battery pack"],
        "answer": "B",
        "hint": "It senses brightness.",
        "explanation": "A light sensor measures the amount of light in the environment."
    },
    {
        "topic": "Engineering",
        "difficulty": "easy",
        "question": "Why do engineers test prototypes?",
        "options": ["A. To reduce development time by skipping testing", "B. To compare different design ideas under realistic conditions", "C. To satisfy customers before selling", "D. To increase manufacturing speed"],
        "answer": "B",
        "hint": "Testing helps improve designs.",
        "explanation": "Prototyping allows engineers to identify weaknesses before final production."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "easy",
        "question": "Why should AI systems be tested with different types of users?",
        "options": ["A. To evaluate fairness across different groups", "B. To reduce processing time", "C. To increase memory usage", "D. To remove personal data"],
        "answer": "A",
        "hint": "AI should work fairly for different people.",
        "explanation": "Testing with diverse users helps reduce bias and improve fairness."
    },
    {
        "topic": "3D Modelling",
        "difficulty": "easy",
        "question": "In 3D modelling, what does 'scale' usually mean?",
        "options": ["A. Rotating the object", "B. Changing the size of an object", "C. Mirroring the object", "D. Grouping several objects"],
        "answer": "B",
        "hint": "Think about making something bigger or smaller.",
        "explanation": "Scaling changes the size of a 3D object."
    },
    {
        "topic": "Python Logic",
        "difficulty": "easy",
        "question": "Which symbol is used for equality comparison in Python?",
        "options": ["A. =", "B. ==", "C. !", "D. =>"],
        "answer": "B",
        "hint": "One symbol assigns. Two symbols compare.",
        "explanation": "In Python, '=' assigns a value, while '==' checks whether two values are equal."
    },
    {
        "topic": "Robotics",
        "difficulty": "easy",
        "question": "A robot moves forward when both wheels turn in the same direction. What happens if the wheels turn in opposite directions?",
        "options": ["A. It may spin or turn", "B. It floats", "C. It stops forever", "D. It becomes heavier"],
        "answer": "A",
        "hint": "Think of left and right wheels pushing in different directions.",
        "explanation": "When wheels rotate in opposite directions, the robot often turns or spins."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "easy",
        "question": "Breaking a big problem into smaller parts is called:",
        "options": ["A. Decoration", "B. Decomposition", "C. Downloading", "D. Duplication"],
        "answer": "B",
        "hint": "The word begins with 'de'.",
        "explanation": "Decomposition means breaking a complex problem into smaller, manageable parts."
    },

    # ---------------- MEDIUM QUESTIONS ----------------
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "What will this code print?\n\nscore = 0\nfor i in range(4):\n    score = score + i\nprint(score)",
        "options": ["A. 4", "B. 5", "C. 6", "D. 10"],
        "answer": "C",
        "hint": "range(4) gives 0, 1, 2, 3.",
        "explanation": "The loop adds 0 + 1 + 2 + 3, which equals 6."
    },
    {
        "topic": "Debugging",
        "difficulty": "medium",
        "question": "What is wrong with this code?\n\nif x = 5:\n    print('Yes')",
        "options": ["A. x should be uppercase", "B. = should be ==", "C. print cannot be used", "D. 5 is not allowed"],
        "answer": "B",
        "hint": "One equals sign assigns. Two equals signs compare.",
        "explanation": "The condition should use '==' because it is comparing x with 5."
    },
    {
        "topic": "Algorithms",
        "difficulty": "medium",
        "question": "Why is binary search faster than checking every item one by one?",
        "options": ["A. It guesses randomly", "B. It removes half the search space each step", "C. It checks every answer twice", "D. It only works on images"],
        "answer": "B",
        "hint": "Binary search keeps dividing the problem.",
        "explanation": "Binary search repeatedly halves the search space, making it efficient for sorted data."
    },
    {
        "topic": "Robotics",
        "difficulty": "medium",
        "question": "A line-following robot keeps drifting left. What is a likely first step?",
        "options": ["A. Ignore the sensor data", "B. Check sensor calibration and wheel speed balance", "C. Remove the battery", "D. Make the robot heavier"],
        "answer": "B",
        "hint": "Think about sensors and motor balance.",
        "explanation": "Drifting may be caused by unequal motor speeds or incorrect sensor readings."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "medium",
        "question": "An AI model performs well in testing but poorly with real users. What might be the problem?",
        "options": ["A. The test data may not represent real-world data", "B. The AI has too many colours", "C. The keyboard is too small", "D. The internet is always wrong"],
        "answer": "A",
        "hint": "Training and testing data must reflect real use cases.",
        "explanation": "If test data is not representative, the AI may not generalise well to real users."
    },
    {
        "topic": "Engineering",
        "difficulty": "medium",
        "question": "Why might a bridge design use triangles in its structure?",
        "options": ["A. Triangles are decorative only", "B. Triangles distribute forces and improve stability", "C. Triangles make bridges float", "D. Triangles remove gravity"],
        "answer": "B",
        "hint": "Triangles are strong shapes in structures.",
        "explanation": "Triangles help distribute forces and prevent deformation, making structures more stable."
    },
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "What will this code print?\n\nnumbers = [2, 4, 6]\nprint(numbers[1])",
        "options": ["A. 2", "B. 4", "C. 6", "D. 1"],
        "answer": "B",
        "hint": "Python list indexing starts at 0.",
        "explanation": "numbers[0] is 2, numbers[1] is 4, and numbers[2] is 6."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "medium",
        "question": "A student creates a flowchart before coding. What skill is being used?",
        "options": ["A. Planning an algorithm", "B. Guessing answers", "C. Avoiding logic", "D. Random drawing"],
        "answer": "A",
        "hint": "A flowchart shows steps before writing code.",
        "explanation": "Flowcharts help programmers plan algorithms clearly before coding."
    },
    {
        "topic": "3D Modelling",
        "difficulty": "medium",
        "question": "Why is it useful to design a 3D model before building a physical prototype?",
        "options": ["A. It allows testing and visualising ideas before using materials", "B. It guarantees the final product cannot fail", "C. It removes the need for engineering", "D. It makes the computer heavier"],
        "answer": "A",
        "hint": "Digital models help test ideas early.",
        "explanation": "3D modelling lets designers visualise, adjust and test ideas before physical production."
    },
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "Which Python structure is best for storing a question together with its answer, hint and explanation?",
        "options": ["A. dictionary", "B. integer", "C. boolean", "D. single character"],
        "answer": "A",
        "hint": "It stores information using key-value pairs.",
        "explanation": "A dictionary stores related data using keys such as 'question', 'answer' and 'hint'."
    },

    # ---------------- HARD QUESTIONS ----------------
    {
        "topic": "Python Logic",
        "difficulty": "hard",
        "question": "What will this code print?\n\nx = 2\nfor i in range(3):\n    x = x * 2\nprint(x)",
        "options": ["A. 6", "B. 8", "C. 12", "D. 16"],
        "answer": "D",
        "hint": "Start with 2 and double it three times.",
        "explanation": "x starts at 2. It becomes 4, then 8, then 16."
    },
    {
        "topic": "Algorithms",
        "difficulty": "hard",
        "question": "Why is sorting data before searching sometimes useful?",
        "options": ["A. Linear search becomes impossible", "B. Sorting reduces memory usage", "C. It allows faster search methods such as binary search", "D. It guarantees every search is successful"],
        "answer": "C",
        "hint": "Some search algorithms require ordered data.",
        "explanation": "Binary search only works on sorted data, but it can search much faster than linear search."
    },
    {
        "topic": "Debugging",
        "difficulty": "hard",
        "question": "A program gives the correct answer for small inputs but becomes very slow for large inputs. What should the programmer consider?",
        "options": ["A. Screen resolution", "B. Algorithm efficiency", "C. Keyboard layout", "D. Variable names"],
        "answer": "B",
        "hint": "Think about how the number of steps grows.",
        "explanation": "Algorithm efficiency matters because some solutions become too slow as input size increases."
    },
    {
        "topic": "Robotics",
        "difficulty": "hard",
        "question": "A robot arm overshoots its target position. What concept is most relevant?",
        "options": ["A. Motor colour", "B. Feedback control", "C. Battery label", "D. File compression"],
        "answer": "B",
        "hint": "The robot needs to compare its actual position with the target.",
        "explanation": "Feedback control allows a robot to adjust movement based on sensor readings."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "hard",
        "question": "Why is explainability important in AI systems used for serious decisions?",
        "options": ["A. It removes all human responsibility", "B. Users need to understand why the AI made a recommendation", "C. It guarantees accuracy", "D. It prevents bias automatically"],
        "answer": "B",
        "hint": "Important decisions need accountability.",
        "explanation": "Explainability helps humans evaluate, trust and challenge AI decisions when necessary."
    },
    {
        "topic": "Engineering",
        "difficulty": "hard",
        "question": "A device works in the lab but fails outdoors. What engineering issue does this suggest?",
        "options": ["A. The software is too short", "B. The design may not have been tested under real operating conditions", "C. The batteries are always faulty", "D. The casing is the wrong colour"],
        "answer": "B",
        "hint": "Real-world conditions can differ from controlled tests.",
        "explanation": "Engineering solutions must be tested in realistic environments to check reliability."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "hard",
        "question": "A programmer notices the same block of code repeated many times. What is a better design?",
        "options": ["A. Copy the code into another file", "B. Repeat the code in every place", "C. Use a function", "D. Replace it with comments"],
        "answer": "C",
        "hint": "Functions help reduce repetition.",
        "explanation": "Functions make code cleaner, reusable and easier to maintain."
    },
    {
        "topic": "Python Logic",
        "difficulty": "hard",
        "question": "What does this condition mean?\n\nif score >= 80 and time_left > 0:",
        "options": ["A. Both conditions must be true", "B. Only score matters", "C. Only time_left matters", "D. Both conditions must be false"],
        "answer": "A",
        "hint": "The word 'and' is important.",
        "explanation": "The condition runs only if score is at least 80 and time_left is greater than 0."
    },
    {
        "topic": "Data Science",
        "difficulty": "hard",
        "question": "Why can an average be misleading?",
        "options": ["A. Extreme values can distort it", "B. It is always impossible to calculate", "C. It cannot use numbers", "D. It ignores all data"],
        "answer": "A",
        "hint": "Think about one very large or very small value.",
        "explanation": "Outliers can pull the average up or down, making it less representative."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "hard",
        "question": "A facial recognition system works better for some groups than others. What should developers investigate?",
        "options": ["A. Bias in training data and testing methods", "B. The colour of the monitor", "C. Whether the computer is new", "D. The length of the file name"],
        "answer": "A",
        "hint": "Unequal performance often comes from unequal data.",
        "explanation": "Bias can occur when training data does not represent different groups fairly."
    },

    # ---------------- ADDITIONAL 30 QUESTIONS ----------------
    {
        "topic": "Python Logic",
        "difficulty": "easy",
        "question": "Which keyword is used to repeat a block of code a known number of times?",
        "options": ["A. for", "B. stop", "C. again", "D. repeatnow"],
        "answer": "A",
        "hint": "It is commonly used with range().",
        "explanation": "A for loop repeats code for each item in a sequence."
    },
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "What will this code print?\n\nname = 'STEM'\nprint(name[0])",
        "options": ["A. S", "B. T", "C. E", "D. M"],
        "answer": "A",
        "hint": "Index 0 means the first character.",
        "explanation": "In Python, strings start at index 0, so name[0] is 'S'."
    },
    {
        "topic": "Debugging",
        "difficulty": "medium",
        "question": "A SyntaxError usually means:",
        "options": ["A. Python cannot understand the structure of the code", "B. The answer is too intelligent", "C. The computer is out of battery", "D. The internet is slow"],
        "answer": "A",
        "hint": "Syntax is about the rules of writing code.",
        "explanation": "A SyntaxError happens when code breaks Python's grammar rules."
    },
    {
        "topic": "Algorithms",
        "difficulty": "easy",
        "question": "Which is the best first step when solving a coding problem?",
        "options": ["A. Understand the problem clearly", "B. Type random code", "C. Copy the longest program", "D. Ignore the input"],
        "answer": "A",
        "hint": "Good solutions start with understanding.",
        "explanation": "Understanding the problem prevents mistakes and helps plan the algorithm."
    },
    {
        "topic": "Robotics",
        "difficulty": "medium",
        "question": "Why do robots use sensors?",
        "options": ["A. To collect information from the environment", "B. To become invisible", "C. To remove the need for code", "D. To make metal stronger"],
        "answer": "A",
        "hint": "Sensors help robots detect things.",
        "explanation": "Sensors allow robots to respond to light, distance, touch, sound or movement."
    },
    {
        "topic": "Engineering",
        "difficulty": "medium",
        "question": "What is a trade-off in engineering?",
        "options": ["A. Choosing between competing priorities", "B. Making everything perfect", "C. Avoiding testing", "D. Removing all constraints"],
        "answer": "A",
        "hint": "For example, lighter materials may be weaker.",
        "explanation": "Engineering often involves balancing cost, strength, weight, speed and safety."
    },
    {
        "topic": "Data Science",
        "difficulty": "medium",
        "question": "Why is data cleaning important?",
        "options": ["A. Dirty or incorrect data can lead to wrong conclusions", "B. It changes numbers into pictures", "C. It deletes all useful data", "D. It makes the screen brighter"],
        "answer": "A",
        "hint": "Bad input can lead to bad output.",
        "explanation": "Data cleaning improves reliability by fixing errors, missing values and inconsistencies."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "medium",
        "question": "What does privacy mean in technology?",
        "options": ["A. Protecting personal information", "B. Sharing all data publicly", "C. Making passwords easy", "D. Removing security"],
        "answer": "A",
        "hint": "Think about personal data.",
        "explanation": "Privacy means keeping personal information safe and used responsibly."
    },
    {
        "topic": "3D Modelling",
        "difficulty": "hard",
        "question": "Why might a designer use iteration in 3D modelling?",
        "options": ["A. To repeatedly improve the model based on testing or feedback", "B. To avoid improving the design", "C. To make only one version forever", "D. To remove creativity"],
        "answer": "A",
        "hint": "Iteration means improving through repeated versions.",
        "explanation": "Iterative design helps improve function, appearance and usability."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "hard",
        "question": "Pattern recognition helps programmers because:",
        "options": ["A. Similar problems may have similar solutions", "B. It removes the need for logic", "C. It only works in art", "D. It prevents all bugs"],
        "answer": "A",
        "hint": "Recognising patterns helps reuse strategies.",
        "explanation": "Pattern recognition helps programmers apply known solution methods to new problems."
    },
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "What is the value of result?\n\nresult = 10 % 3",
        "options": ["A. 1", "B. 3", "C. 0", "D. 10"],
        "answer": "A",
        "hint": "% gives the remainder.",
        "explanation": "10 divided by 3 leaves a remainder of 1."
    },
    {
        "topic": "Python Logic",
        "difficulty": "hard",
        "question": "Why are dictionaries useful in this quiz program?",
        "options": ["A. They store related question details using keys", "B. They make questions disappear", "C. They only store colours", "D. They prevent user input"],
        "answer": "A",
        "hint": "Each question has topic, difficulty, hint and explanation.",
        "explanation": "Dictionaries organise related information clearly using key-value pairs."
    },
    {
        "topic": "Debugging",
        "difficulty": "hard",
        "question": "A logic error is difficult because:",
        "options": ["A. The program may run but produce the wrong result", "B. The program always refuses to start", "C. The keyboard breaks", "D. Python deletes the file"],
        "answer": "A",
        "hint": "The code can run, but the thinking may be wrong.",
        "explanation": "Logic errors are hard because the syntax is valid but the algorithm is incorrect."
    },
    {
        "topic": "Algorithms",
        "difficulty": "hard",
        "question": "Which solution is usually better for repeated calculations?",
        "options": ["A. A loop or function", "B. Typing every calculation separately", "C. Guessing", "D. Restarting Python"],
        "answer": "A",
        "hint": "Reusable structures reduce repetition.",
        "explanation": "Loops and functions make repeated calculations more efficient and maintainable."
    },
    {
        "topic": "Robotics",
        "difficulty": "hard",
        "question": "Why might a robot need both sensors and actuators?",
        "options": ["A. Sensors detect information; actuators create movement", "B. Both only store text", "C. Sensors make sound; actuators make passwords", "D. Neither is useful"],
        "answer": "A",
        "hint": "One senses, one acts.",
        "explanation": "Sensors collect input while actuators such as motors produce physical action."
    },
    {
        "topic": "Engineering",
        "difficulty": "easy",
        "question": "Which is most important when designing a medical robot?",
        "options": ["A. Safety and reliability", "B. Bright colours only", "C. Random movement", "D. Maximum noise"],
        "answer": "A",
        "hint": "Medical tools affect people directly.",
        "explanation": "Safety and reliability are critical when technology is used in healthcare."
    },
    {
        "topic": "Data Science",
        "difficulty": "easy",
        "question": "What is data?",
        "options": ["A. Information that can be collected and analysed", "B. A type of robot wheel", "C. A Python error only", "D. A computer cable"],
        "answer": "A",
        "hint": "Data can be numbers, text or observations.",
        "explanation": "Data is information that can be used for analysis and decision-making."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "easy",
        "question": "Should humans still check important AI decisions?",
        "options": ["A. Yes", "B. No, AI is always perfect", "C. Only on Fridays", "D. Only if the computer is old"],
        "answer": "A",
        "hint": "AI can make mistakes.",
        "explanation": "Human oversight is important because AI systems can be biased or incorrect."
    },
    {
        "topic": "3D Modelling",
        "difficulty": "medium",
        "question": "What is a prototype?",
        "options": ["A. An early model used for testing", "B. A finished perfect product", "C. A broken computer", "D. A password"],
        "answer": "A",
        "hint": "It is built before the final version.",
        "explanation": "A prototype is an early version used to test and improve a design."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "medium",
        "question": "Abstraction means:",
        "options": ["A. Focusing on important details and ignoring unnecessary ones", "B. Adding every detail possible", "C. Refusing to simplify", "D. Drawing only circles"],
        "answer": "A",
        "hint": "It helps simplify complex problems.",
        "explanation": "Abstraction helps programmers focus on essential features of a problem."
    },
    {
        "topic": "Python Logic",
        "difficulty": "medium",
        "question": "What will this code print?\n\nx = 7\nif x > 5:\n    print('High')\nelse:\n    print('Low')",
        "options": ["A. High", "B. Low", "C. 7", "D. Error"],
        "answer": "A",
        "hint": "7 is greater than 5.",
        "explanation": "Since x > 5 is true, the program prints 'High'."
    },
    {
        "topic": "Python Logic",
        "difficulty": "hard",
        "question": "What is the output?\n\nitems = ['a', 'b', 'c']\nprint(len(items))",
        "options": ["A. 2", "B. 3", "C. c", "D. items"],
        "answer": "B",
        "hint": "len() counts how many items are inside.",
        "explanation": "There are three items in the list: 'a', 'b' and 'c'."
    },
    {
        "topic": "Debugging",
        "difficulty": "medium",
        "question": "Why is testing with only one example risky?",
        "options": ["A. The program may fail for other inputs", "B. It guarantees correctness", "C. It removes all bugs", "D. It makes code shorter"],
        "answer": "A",
        "hint": "One test case is not enough.",
        "explanation": "Programs should be tested with different cases, including edge cases."
    },
    {
        "topic": "Algorithms",
        "difficulty": "medium",
        "question": "What is an edge case?",
        "options": ["A. An unusual input that may reveal a problem", "B. A sharp corner of a monitor", "C. A type of robot arm", "D. A deleted answer"],
        "answer": "A",
        "hint": "It tests the limits of the program.",
        "explanation": "Edge cases help check whether a program works under unusual or extreme conditions."
    },
    {
        "topic": "Robotics",
        "difficulty": "medium",
        "question": "A robot vacuum detects an obstacle. What should its program likely do next?",
        "options": ["A. Change direction or stop safely", "B. Speed up blindly", "C. Ignore the obstacle", "D. Delete its sensors"],
        "answer": "A",
        "hint": "Safety matters when obstacles are detected.",
        "explanation": "Robots should use sensor input to make safe decisions."
    },
    {
        "topic": "Engineering",
        "difficulty": "hard",
        "question": "Why is failure useful in engineering?",
        "options": ["A. It gives information for improving the design", "B. It means the project must end", "C. It proves science is useless", "D. It should always be hidden"],
        "answer": "A",
        "hint": "Failure can teach what needs to change.",
        "explanation": "Engineers learn from failure by identifying weaknesses and improving the design."
    },
    {
        "topic": "Data Science",
        "difficulty": "hard",
        "question": "Correlation does not always mean causation. What does this mean?",
        "options": ["A. Two things may be related without one directly causing the other", "B. Data is always wrong", "C. Graphs cannot be used", "D. Numbers cannot show patterns"],
        "answer": "A",
        "hint": "A relationship does not always prove cause.",
        "explanation": "Two variables can move together due to coincidence or another hidden factor."
    },
    {
        "topic": "AI Ethics",
        "difficulty": "hard",
        "question": "Why should AI developers document how a model was trained?",
        "options": ["A. To improve transparency, accountability and future review", "B. To make the file longer only", "C. To hide the process", "D. To prevent testing"],
        "answer": "A",
        "hint": "Documentation helps others understand and evaluate the system.",
        "explanation": "Clear documentation supports responsible AI development and review."
    },
    {
        "topic": "3D Modelling",
        "difficulty": "easy",
        "question": "Which view is useful for seeing a 3D object from above?",
        "options": ["A. Top view", "B. Password view", "C. Sound view", "D. Random view"],
        "answer": "A",
        "hint": "It is the view from the top.",
        "explanation": "Top view helps designers understand the layout from above."
    },
    {
        "topic": "Computational Thinking",
        "difficulty": "easy",
        "question": "Why do programmers use comments?",
        "options": ["A. To explain what the code does", "B. To make Python ignore the whole program", "C. To slow the computer", "D. To change the screen colour"],
        "answer": "A",
        "hint": "Comments help humans understand code.",
        "explanation": "Comments are notes that explain code and make programs easier to understand."
    }
]

# ============================================================
# Helper Functions
# ============================================================

def print_header(score, streak, question_number, total_questions):
    print("\n" + "=" * 60)
    print("THINKCODE: bSTEM INTELLIGENCE QUIZ")
    print("Question:", str(question_number) + "/" + str(total_questions),
          "| Score:", score,
          "| Streak:", streak)
    print("=" * 60)


def get_difficulty_level(streak, wrong_count):
    if streak >= 2:
        return "hard"
    elif wrong_count >= 2:
        return "easy"
    else:
        return "medium"


def filter_questions_by_difficulty(question_bank, difficulty, used_questions):
    available = []

    for q in question_bank:
        if q["difficulty"] == difficulty and q not in used_questions:
            available.append(q)

    return available


def choose_adaptive_question(question_bank, used_questions, streak, wrong_count):
    preferred_difficulty = get_difficulty_level(streak, wrong_count)

    available = filter_questions_by_difficulty(
        question_bank,
        preferred_difficulty,
        used_questions
    )

    if len(available) == 0:
        available = [q for q in question_bank if q not in used_questions]

    return random.choice(available)


def get_confidence():
    while True:
        confidence = input(
            "\nHow confident are you? "
            "1 = unsure, 2 = fairly confident, 3 = very confident: "
        ).strip()

        if confidence in ["1", "2", "3"]:
            return int(confidence)
        else:
            print("Please enter 1, 2 or 3.")


def ask_question(q):
    print("\nTopic:", q["topic"])
    print("Difficulty:", q["difficulty"].upper())
    print("\n" + q["question"])
    print()

    for option in q["options"]:
        print(option)

    confidence = get_confidence()
    used_hint = False

    while True:
        answer = input("\nEnter A, B, C or D. Type H for hint: ").upper().strip()

        if answer == "H":
            if not used_hint:
                print("\nHint:", q["hint"])
                used_hint = True
            else:
                print("You have already used the hint for this question.")

        elif answer in ["A", "B", "C", "D"]:
            return answer, used_hint, confidence

        else:
            print("Invalid input. Please enter A, B, C, D or H.")


def update_topic_stats(topic_stats, topic, is_correct):
    if topic not in topic_stats:
        topic_stats[topic] = {"correct": 0, "total": 0}

    topic_stats[topic]["total"] += 1

    if is_correct:
        topic_stats[topic]["correct"] += 1


def update_difficulty_stats(difficulty_stats, difficulty, is_correct):
    if difficulty not in difficulty_stats:
        difficulty_stats[difficulty] = {"correct": 0, "total": 0}

    difficulty_stats[difficulty]["total"] += 1

    if is_correct:
        difficulty_stats[difficulty]["correct"] += 1


def update_confidence_stats(confidence_stats, confidence, is_correct):
    confidence_stats["total"] += 1

    if confidence == 3 and is_correct:
        confidence_stats["confident_correct"] += 1

    elif confidence == 3 and not is_correct:
        confidence_stats["confident_wrong"] += 1

    elif confidence == 1 and is_correct:
        confidence_stats["unsure_correct"] += 1

    elif confidence == 1 and not is_correct:
        confidence_stats["unsure_wrong"] += 1


def print_percentage_report(stats_dictionary):
    for key in stats_dictionary:
        correct = stats_dictionary[key]["correct"]
        total = stats_dictionary[key]["total"]
        percentage = int((correct / total) * 100)

        print("-", key + ":", str(percentage) + "%", "(" + str(correct) + "/" + str(total) + ")")


def show_final_report(score, topic_stats, difficulty_stats, confidence_stats, total_questions):
    print("\n" + "=" * 60)
    print("FINAL PERFORMANCE REPORT")
    print("=" * 60)

    print("\nFinal Score:", score)
    print("Questions Attempted:", total_questions)

    print("\nTopic Performance:")
    print_percentage_report(topic_stats)

    print("\nDifficulty Performance:")
    print_percentage_report(difficulty_stats)

    print("\nConfidence Analysis:")
    print("- Very confident and correct:", confidence_stats["confident_correct"])
    print("- Very confident but incorrect:", confidence_stats["confident_wrong"])
    print("- Unsure but correct:", confidence_stats["unsure_correct"])
    print("- Unsure and incorrect:", confidence_stats["unsure_wrong"])

    print("\nMetacognition Reflection:")

    if confidence_stats["confident_wrong"] >= 2:
        print("You were very confident but incorrect in some questions.")
        print("This suggests that you should slow down, check assumptions and test your reasoning.")

    elif confidence_stats["unsure_correct"] >= 2:
        print("You answered some questions correctly even when unsure.")
        print("This suggests that your reasoning may be stronger than your confidence.")

    else:
        print("Your confidence and accuracy were reasonably aligned.")

    print("\nOverall Reflection:")

    max_score = total_questions * 3

    if score >= max_score * 0.8:
        print("Excellent performance. You showed strong STEM reasoning and computational thinking.")
    elif score >= max_score * 0.5:
        print("Good attempt. You showed solid understanding, with room to improve in harder questions.")
    else:
        print("Keep practising. Focus on reading questions carefully and using hints strategically.")



# ============================================================
# Main Game
# ============================================================

def play_game():
    while True:
        print("\n" + "=" * 60)
        print("WELCOME TO THINKCODE")
        print("=" * 60)
        print("This quiz tests Python, robotics, AI ethics, algorithms,")
        print("engineering thinking, data science and 3D modelling.")
        print("How many questions would you like?")
        print("1. 10 Questions")
        print("2. 20 Questions")
        print("3. 30 Questions")

        choice = input("Enter 1, 2 or 3: ").strip()

        if choice == "1":
            total_questions = 10
            break
        elif choice == "2":
            total_questions = 20
            break
        elif choice == "3":
            total_questions = 30
            break
        else:
            print("Please enter 1, 2 or 3.")

    if total_questions > len(questions):
        total_questions = len(questions)

    score = 0
    streak = 0
    wrong_count = 0
    used_questions = []

    topic_stats = {}
    difficulty_stats = {}

    confidence_stats = {
        "total": 0,
        "confident_correct": 0,
        "confident_wrong": 0,
        "unsure_correct": 0,
        "unsure_wrong": 0
    }


    print("\nYou chose " + str(total_questions) + " questions.")

    print("\nRules:")
    print("- You will answer " + str(total_questions) + " questions.")
    print("- Correct answer: +3 points")
    print("- Hint used: -1 point")
    print("- Wrong answer: 0 points")
    print("- Two correct answers in a row unlock harder questions.")
    print("- Two wrong answers may move you to easier questions.")
    print("- Before each answer, you will rate your confidence.")
    print("- After each question, you will receive an explanation.")

    input("\nPress Enter to begin...")

    for question_number in range(1, total_questions + 1):
        print_header(score, streak, question_number, total_questions)

        q = choose_adaptive_question(questions, used_questions, streak, wrong_count)
        used_questions.append(q)

        user_answer, used_hint, confidence = ask_question(q)

        is_correct = (user_answer == q["answer"])

        if is_correct:
            points = 3

            if used_hint:
                points -= 1

            score += points
            streak += 1
            wrong_count = 0

            print("\nCorrect! You earned", points, "points.")

        else:
            streak = 0
            wrong_count += 1

            print("\nIncorrect. The correct answer was", q["answer"] + ".")

        print("\nExplanation:")
        print(q["explanation"])

        update_topic_stats(topic_stats, q["topic"], is_correct)
        update_difficulty_stats(difficulty_stats, q["difficulty"], is_correct)
        update_confidence_stats(confidence_stats, confidence, is_correct)

        input("\nPress Enter to continue...")

    show_final_report(
        score,
        topic_stats,
        difficulty_stats,
        confidence_stats,
        total_questions
    )


# Start the game
play_game()
