import json
from sqlalchemy.orm import Session
from backend.models import Lesson, Exercise

def seed_database(db: Session):
    if db.query(Lesson).count() > 0:
        return
    
    lessons_data = [
        {
            "title": "Understanding len()",
            "description": "Learn how to find the length of sequences in Python",
            "function_name": "len()",
            "theory": "The len() function returns the number of items in a container. It works with strings, lists, tuples, dictionaries, sets, and other sequence types. Time complexity is O(1) as Python stores the length of containers.",
            "complexity": "O(1) - Constant time",
            "implementation_steps": json.dumps([
                "Python retrieves the ob_size field from the object's C structure",
                "For sequences, this field stores the cached length value",
                "The cached value is returned directly without counting",
                "No iteration is needed, making it very fast"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does len([1, 2, 3, 4, 5]) return?",
                    "options": json.dumps(["3", "4", "5", "6"]),
                    "correct_answer": "5",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete the code: result = ___(['a', 'b', 'c'])",
                    "options": None,
                    "correct_answer": "len",
                    "code_template": "result = ___(['a', 'b', 'c'])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(len('Hello'))",
                    "options": json.dumps(["4", "5", "6", "Error"]),
                    "correct_answer": "5",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how len() works internally:",
                    "options": json.dumps([
                        "Return the cached value",
                        "Access the object's C structure",
                        "Retrieve the ob_size field",
                        "Function is called with an object"
                    ]),
                    "correct_answer": json.dumps([
                        "Function is called with an object",
                        "Access the object's C structure",
                        "Retrieve the ob_size field",
                        "Return the cached value"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Write code to find the length of a dictionary with keys 'a', 'b', 'c':",
                    "options": None,
                    "correct_answer": "len({'a': 1, 'b': 2, 'c': 3})",
                    "code_template": "my_dict = {'a': 1, 'b': 2, 'c': 3}\nresult = ___"
                }
            ]
        },
        {
            "title": "Understanding sum()",
            "description": "Master the sum() function for adding numeric sequences",
            "function_name": "sum()",
            "theory": "The sum() function adds all items in an iterable. It takes an optional start parameter (default 0) and returns the sum of start plus all items. Works with numbers in lists, tuples, and other iterables.",
            "complexity": "O(n) - Linear time, where n is the number of elements",
            "implementation_steps": json.dumps([
                "Initialize accumulator with the start value (default 0)",
                "Iterate through each element in the iterable",
                "Add each element to the accumulator",
                "Return the final accumulated value"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does sum([10, 20, 30]) return?",
                    "options": json.dumps(["30", "40", "50", "60"]),
                    "correct_answer": "60",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: total = ___(range(1, 5))",
                    "options": None,
                    "correct_answer": "sum",
                    "code_template": "total = ___(range(1, 5))"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(sum([5, 5, 5], 10))",
                    "options": json.dumps(["15", "20", "25", "30"]),
                    "correct_answer": "25",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how sum() works:",
                    "options": json.dumps([
                        "Return the accumulated total",
                        "Add current element to accumulator",
                        "Initialize accumulator with start value",
                        "Iterate through each element"
                    ]),
                    "correct_answer": json.dumps([
                        "Initialize accumulator with start value",
                        "Iterate through each element",
                        "Add current element to accumulator",
                        "Return the accumulated total"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Calculate the sum of numbers from 1 to 10:",
                    "options": None,
                    "correct_answer": "sum(range(1, 11))",
                    "code_template": "result = ___"
                }
            ]
        },
        {
            "title": "Understanding max()",
            "description": "Find the largest element in a sequence with max()",
            "function_name": "max()",
            "theory": "The max() function returns the largest item from an iterable or the largest of two or more arguments. It can take a key function for custom comparison logic. Raises ValueError if the iterable is empty.",
            "complexity": "O(n) - Linear time, must check all elements",
            "implementation_steps": json.dumps([
                "Initialize maximum with the first element (or -infinity)",
                "Iterate through remaining elements",
                "Compare each element with current maximum",
                "Update maximum if current element is larger",
                "Return the maximum value found"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does max([3, 7, 2, 9, 1]) return?",
                    "options": json.dumps(["3", "7", "9", "1"]),
                    "correct_answer": "9",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: largest = ___([100, 50, 200])",
                    "options": None,
                    "correct_answer": "max",
                    "code_template": "largest = ___([100, 50, 200])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(max('abc'))",
                    "options": json.dumps(["'a'", "'b'", "'c'", "Error"]),
                    "correct_answer": "'c'",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how max() finds the maximum:",
                    "options": json.dumps([
                        "Return the maximum value",
                        "Update maximum if element is larger",
                        "Initialize maximum with first element",
                        "Compare each element with current max"
                    ]),
                    "correct_answer": json.dumps([
                        "Initialize maximum with first element",
                        "Compare each element with current max",
                        "Update maximum if element is larger",
                        "Return the maximum value"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Find the maximum of three numbers: 45, 23, 67",
                    "options": None,
                    "correct_answer": "max(45, 23, 67)",
                    "code_template": "result = ___"
                }
            ]
        },
        {
            "title": "Understanding min()",
            "description": "Find the smallest element in a sequence with min()",
            "function_name": "min()",
            "theory": "The min() function returns the smallest item from an iterable or the smallest of two or more arguments. Like max(), it can take a key function for custom comparison. Raises ValueError if the iterable is empty.",
            "complexity": "O(n) - Linear time, must check all elements",
            "implementation_steps": json.dumps([
                "Initialize minimum with the first element (or +infinity)",
                "Iterate through remaining elements",
                "Compare each element with current minimum",
                "Update minimum if current element is smaller",
                "Return the minimum value found"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does min([8, 3, 6, 1, 9]) return?",
                    "options": json.dumps(["1", "3", "6", "8"]),
                    "correct_answer": "1",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: smallest = ___([15, 5, 25])",
                    "options": None,
                    "correct_answer": "min",
                    "code_template": "smallest = ___([15, 5, 25])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(min([10, -5, 0]))",
                    "options": json.dumps(["-5", "0", "10", "Error"]),
                    "correct_answer": "-5",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how min() finds the minimum:",
                    "options": json.dumps([
                        "Update minimum if element is smaller",
                        "Return the minimum value",
                        "Compare each element with current min",
                        "Initialize minimum with first element"
                    ]),
                    "correct_answer": json.dumps([
                        "Initialize minimum with first element",
                        "Compare each element with current min",
                        "Update minimum if element is smaller",
                        "Return the minimum value"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Find the minimum temperature from the list: [22, 18, 25, 15]",
                    "options": None,
                    "correct_answer": "min([22, 18, 25, 15])",
                    "code_template": "temperatures = [22, 18, 25, 15]\nlowest = ___"
                }
            ]
        },
        {
            "title": "Understanding range()",
            "description": "Generate sequences of numbers with range()",
            "function_name": "range()",
            "theory": "The range() function returns an immutable sequence of numbers. It can take 1, 2, or 3 arguments: range(stop), range(start, stop), or range(start, stop, step). It generates numbers on-demand (lazy evaluation) for memory efficiency.",
            "complexity": "O(1) - Constant time creation, O(1) space (lazy evaluation)",
            "implementation_steps": json.dumps([
                "Parse arguments: start (default 0), stop (required), step (default 1)",
                "Create a range object with these parameters",
                "When iterated, generate values starting from 'start'",
                "Increment by 'step' until reaching 'stop' (exclusive)",
                "No actual list is created in memory"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "How many numbers does range(5) generate?",
                    "options": json.dumps(["4", "5", "6", "Infinite"]),
                    "correct_answer": "5",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: numbers = list(___(1, 10, 2))",
                    "options": None,
                    "correct_answer": "range",
                    "code_template": "numbers = list(___(1, 10, 2))"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(list(range(3, 8)))",
                    "options": json.dumps(["[3, 4, 5, 6, 7]", "[3, 4, 5, 6, 7, 8]", "[4, 5, 6, 7]", "[3, 8]"]),
                    "correct_answer": "[3, 4, 5, 6, 7]",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how range() works:",
                    "options": json.dumps([
                        "Generate next value by adding step",
                        "Create range object with parameters",
                        "Parse start, stop, and step arguments",
                        "Continue until stop value is reached"
                    ]),
                    "correct_answer": json.dumps([
                        "Parse start, stop, and step arguments",
                        "Create range object with parameters",
                        "Generate next value by adding step",
                        "Continue until stop value is reached"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Create a range of even numbers from 0 to 10:",
                    "options": None,
                    "correct_answer": "range(0, 11, 2)",
                    "code_template": "even_numbers = ___"
                }
            ]
        }
    ]
    
    for lesson_data in lessons_data:
        exercises = lesson_data.pop("exercises")
        
        lesson = Lesson(**lesson_data)
        db.add(lesson)
        db.flush()
        
        for exercise_data in exercises:
            exercise_data["lesson_id"] = lesson.id
            exercise = Exercise(**exercise_data)
            db.add(exercise)
    
    db.commit()
