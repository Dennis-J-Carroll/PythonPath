import json
from sqlalchemy.orm import Session
from backend.models import Lesson, Exercise

def seed_database(db: Session):
    # Clear existing data and re-seed
    db.query(Exercise).delete()
    db.query(Lesson).delete()
    db.commit()
    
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
        },
        {
            "title": "Understanding abs()",
            "description": "Get the absolute value of numbers with abs()",
            "function_name": "abs()",
            "theory": "The abs() function returns the absolute value of a number. For real numbers, it returns the non-negative value. For complex numbers, it returns the magnitude. Works with integers, floats, and complex numbers.",
            "complexity": "O(1) - Constant time",
            "implementation_steps": json.dumps([
                "Check if the number is negative",
                "If negative, return the negation (positive value)",
                "If positive or zero, return the number unchanged",
                "For complex numbers, calculate sqrt(real² + imaginary²)"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does abs(-42) return?",
                    "options": json.dumps(["-42", "0", "42", "Error"]),
                    "correct_answer": "42",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: distance = ___(-15)",
                    "options": None,
                    "correct_answer": "abs",
                    "code_template": "distance = ___(-15)"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(abs(3.14))",
                    "options": json.dumps(["-3.14", "3", "3.14", "4"]),
                    "correct_answer": "3.14",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how abs() works:",
                    "options": json.dumps([
                        "Return the result",
                        "Check if the number is negative",
                        "Negate if negative, keep if positive",
                        "Receive the input number"
                    ]),
                    "correct_answer": json.dumps([
                        "Receive the input number",
                        "Check if the number is negative",
                        "Negate if negative, keep if positive",
                        "Return the result"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Calculate the absolute difference between -10 and 5:",
                    "options": None,
                    "correct_answer": "abs(-10 - 5)",
                    "code_template": "difference = ___"
                }
            ]
        },
        {
            "title": "Understanding all()",
            "description": "Check if all elements in an iterable are true with all()",
            "function_name": "all()",
            "theory": "The all() function returns True if all elements in an iterable are true (or if the iterable is empty). It's equivalent to a series of AND operations. Short-circuits on the first False value for efficiency.",
            "complexity": "O(n) - Linear time, but can short-circuit early",
            "implementation_steps": json.dumps([
                "Start with result = True",
                "Iterate through each element",
                "If any element is False, return False immediately",
                "If all elements checked and none were False, return True",
                "Return True for empty iterables"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does all([True, True, False]) return?",
                    "options": json.dumps(["True", "False", "None", "Error"]),
                    "correct_answer": "False",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: result = ___([1, 2, 3, 4])",
                    "options": None,
                    "correct_answer": "all",
                    "code_template": "result = ___([1, 2, 3, 4])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(all([]))",
                    "options": json.dumps(["True", "False", "None", "Error"]),
                    "correct_answer": "True",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how all() works:",
                    "options": json.dumps([
                        "Return True if no False found",
                        "Check each element's truth value",
                        "Start with empty iterable check",
                        "Return False if any element is False"
                    ]),
                    "correct_answer": json.dumps([
                        "Start with empty iterable check",
                        "Check each element's truth value",
                        "Return False if any element is False",
                        "Return True if no False found"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Check if all numbers in a list are positive:",
                    "options": None,
                    "correct_answer": "all(x > 0 for x in numbers)",
                    "code_template": "numbers = [1, 2, 3, 4, 5]\nare_positive = ___"
                }
            ]
        },
        {
            "title": "Understanding any()",
            "description": "Check if any element in an iterable is true with any()",
            "function_name": "any()",
            "theory": "The any() function returns True if any element in an iterable is true. Returns False if all elements are false or if the iterable is empty. It's equivalent to a series of OR operations. Short-circuits on the first True value.",
            "complexity": "O(n) - Linear time, but can short-circuit early",
            "implementation_steps": json.dumps([
                "Start with result = False",
                "Iterate through each element",
                "If any element is True, return True immediately",
                "If all elements checked and none were True, return False",
                "Return False for empty iterables"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does any([False, True, False]) return?",
                    "options": json.dumps(["True", "False", "None", "Error"]),
                    "correct_answer": "True",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: has_zeros = ___([0, 1, 2])",
                    "options": None,
                    "correct_answer": "any",
                    "code_template": "has_zeros = ___([0, 1, 2])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(any([]))",
                    "options": json.dumps(["True", "False", "None", "Error"]),
                    "correct_answer": "False",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how any() works:",
                    "options": json.dumps([
                        "Return False if no True found",
                        "Check each element's truth value",
                        "Start with empty iterable check",
                        "Return True if any element is True"
                    ]),
                    "correct_answer": json.dumps([
                        "Start with empty iterable check",
                        "Check each element's truth value",
                        "Return True if any element is True",
                        "Return False if no True found"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Check if any number in a list is negative:",
                    "options": None,
                    "correct_answer": "any(x < 0 for x in numbers)",
                    "code_template": "numbers = [1, -2, 3, 4]\nhas_negative = ___"
                }
            ]
        },
        {
            "title": "Understanding sorted()",
            "description": "Sort any iterable with sorted()",
            "function_name": "sorted()",
            "theory": "The sorted() function returns a new sorted list from any iterable. Unlike list.sort(), it doesn't modify the original and works with any iterable. Accepts key and reverse parameters for custom sorting.",
            "complexity": "O(n log n) - Timsort algorithm",
            "implementation_steps": json.dumps([
                "Convert iterable to a list (if not already)",
                "Apply Timsort algorithm (hybrid of merge and insertion sort)",
                "Use key function for comparison (if provided)",
                "Apply reverse order if reverse=True",
                "Return new sorted list"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does sorted([3, 1, 4, 1, 5]) return?",
                    "options": json.dumps(["[3, 1, 4, 1, 5]", "[1, 1, 3, 4, 5]", "[5, 4, 3, 1, 1]", "[1, 3, 4, 5]"]),
                    "correct_answer": "[1, 1, 3, 4, 5]",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: ordered = ___([5, 2, 8, 1])",
                    "options": None,
                    "correct_answer": "sorted",
                    "code_template": "ordered = ___([5, 2, 8, 1])"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(sorted('python'))",
                    "options": json.dumps(["'python'", "['p','y','t','h','o','n']", "['h','n','o','p','t','y']", "Error"]),
                    "correct_answer": "['h','n','o','p','t','y']",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how sorted() works:",
                    "options": json.dumps([
                        "Return new sorted list",
                        "Apply sorting algorithm",
                        "Convert iterable to list",
                        "Use key function if provided"
                    ]),
                    "correct_answer": json.dumps([
                        "Convert iterable to list",
                        "Use key function if provided",
                        "Apply sorting algorithm",
                        "Return new sorted list"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Sort a list of strings by their length:",
                    "options": None,
                    "correct_answer": "sorted(words, key=len)",
                    "code_template": "words = ['apple', 'pie', 'banana', 'a']\nby_length = ___"
                }
            ]
        },
        {
            "title": "Understanding zip()",
            "description": "Combine multiple iterables with zip()",
            "function_name": "zip()",
            "theory": "The zip() function creates an iterator that aggregates elements from multiple iterables. It stops when the shortest iterable is exhausted. Returns tuples containing one element from each iterable at the same position.",
            "complexity": "O(n) - Linear time, where n is the length of shortest iterable",
            "implementation_steps": json.dumps([
                "Accept multiple iterables as arguments",
                "Create iterators for each iterable",
                "Loop until any iterator is exhausted",
                "At each step, get one element from each iterator",
                "Yield a tuple containing all elements"
            ]),
            "exercises": [
                {
                    "exercise_type": "multiple_choice",
                    "question": "What does list(zip([1, 2], ['a', 'b'])) return?",
                    "options": json.dumps(["[(1, 'a'), (2, 'b')]", "[1, 2, 'a', 'b']", "[(1, 2), ('a', 'b')]", "Error"]),
                    "correct_answer": "[(1, 'a'), (2, 'b')]",
                    "code_template": None
                },
                {
                    "exercise_type": "fill_in_blank",
                    "question": "Complete: pairs = list(___(names, ages))",
                    "options": None,
                    "correct_answer": "zip",
                    "code_template": "names = ['Alice', 'Bob']\nages = [25, 30]\npairs = list(___(names, ages))"
                },
                {
                    "exercise_type": "match_output",
                    "question": "What is the output of: print(list(zip('abc', [1, 2, 3, 4])))",
                    "options": json.dumps(["[('a', 1), ('b', 2), ('c', 3)]", "[('a', 1), ('b', 2), ('c', 3), (None, 4)]", "Error", "[('a', 1), ('b', 2), ('c', 3), ('d', 4)]"]),
                    "correct_answer": "[('a', 1), ('b', 2), ('c', 3)]",
                    "code_template": None
                },
                {
                    "exercise_type": "order_steps",
                    "question": "Order the steps of how zip() works:",
                    "options": json.dumps([
                        "Yield tuple of elements",
                        "Get next element from each iterator",
                        "Create iterators for inputs",
                        "Check if any iterator is exhausted"
                    ]),
                    "correct_answer": json.dumps([
                        "Create iterators for inputs",
                        "Check if any iterator is exhausted",
                        "Get next element from each iterator",
                        "Yield tuple of elements"
                    ]),
                    "code_template": None
                },
                {
                    "exercise_type": "code_completion",
                    "question": "Combine two lists into a dictionary:",
                    "options": None,
                    "correct_answer": "dict(zip(keys, values))",
                    "code_template": "keys = ['a', 'b', 'c']\nvalues = [1, 2, 3]\nresult = ___"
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