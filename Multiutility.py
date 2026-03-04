import datetime, time, math, random, uuid, importlib
print("===========================")
print("Welcome to Multi-Utility Toolkit")
print("===========================")
while True:
    print('''Choose an option:
    1. Datetime and Time Operations
    2. Mathematical Operations
    3. Random Data Generation
    4. Generate Unique Identifiers (UUID)
    5. File Operations (Custom Module)
    6. Explore Module Attributes (dir())
    7. Exit''')
    print("===========================")
    choice = int(input("Enter your choice (1-7): "))
    match choice:
        case 1:
            print('''Datetime and Time Operations:
1. Display current date and time
2. Calculate difference between two dates/times
3. Format date into custom format
4. Stopwatch
5. Countdown Timer
6. Back to Main Menu''')
            dt_choice = int(input("Enter your choice (1-6): "))
            match dt_choice:
                case 1:
                    now = datetime.datetime.now()
                    print("Current date and time:", now)
                case 2:
                    date1_str = input("Enter first date (YYYY-MM-DD): ")
                    date2_str = input("Enter second date (YYYY-MM-DD): ")
                    date1 = datetime.datetime.strptime(date1_str, "%Y-%m-%d")
                    date2 = datetime.datetime.strptime(date2_str, "%Y-%m-%d")
                    diff = date2 - date1
                    print(f"Difference: {diff.days} days")
                case 3:
                    date_str = input("Enter a date (YYYY-MM-DD): ").strip()
                    while True:
                        try:
                            date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                            break
                        except ValueError:
                            print("Invalid Date Format. Please enter YYYY-MM-DD format.")
                            continue
                    print('''Format Guide:
YYYY - 4 digit year
MM - 2 digit month
DD - 2 digit day''')
                    try:
                        custom_format = input("Enter custom format: ")
                        converted_format = (custom_format.replace("YYYY", "%Y")
                                            .replace("MM", "%m")
                                            .replace("DD", "%d"))
                        formatted_date = date_obj.strftime(converted_format)
                        if formatted_date == custom_format and any(char.isaplha() for char in custom_format):
                            print("Warning: Invalid Date format. Use the format guide provided.")
                        print("Formatted date:", formatted_date)
                    except Exception as e:
                        print("Error occured during formatting. Please try again.")
                        continue
                case 4:
                    input("Press Enter to start the stopwatch and Ctrl+C to stop it...")
                    start_time = time.time()  # Capture the exact moment we start

                    try:
                        while True:
                            current_elapsed = time.time() - start_time 
                            print(f"Elapsed time: {current_elapsed:.2f} seconds", end='\r')
                            
                            time.sleep(0.05) # Smoother updates than 0.1
                    except KeyboardInterrupt:
                        total_time = time.time() - start_time
                        print(f"\nStopwatch stopped.")
                        print(f"Total elapsed time: {total_time:.2f} seconds")
                case 5:
                    seconds = int(input("Enter countdown time in seconds: "))
                    print("Countdown started...")
                    while seconds > 0 or seconds == 0:
                        print(f"Time remaining: {seconds} seconds", end='\r')
                        time.sleep(1)
                        seconds -= 1
                    print("\nCountdown finished!")
                case 6:
                    continue
                case _:
                    print("Invalid choice. Please try again.")
        case 2:
            print('''Mathematical Operations:
1. Calculate factorial
2. Solve Compound Interest
3. Trigonometric calculations
4. Area of Geometric Shapes
5. Back to Main Menu''')
            math_choice = int(input("Enter your choice (1-5): "))
            match math_choice:
                case 1:
                    try:
                        num = int(input("Enter a number to find the Factorial: "))
                        print(f"Factorial of {num} is {math.factorial(num)}")
                    except ValueError:
                        print("Invalid input. Please enter a valid integer.")
                        continue
                case 2:
                    try:
                        pr_amt = float(input("Enter the principal amount: "))
                        rate = float(input("Enter the annual interest rate (in %): "))
                        time = float(input("Enter the time in years: "))
                        ci = pr_amt * math.pow((1+rate/100), time) - pr_amt
                        print(f"Compound Interest: {ci:.2f}")
                    except ValueError:
                        print("Invalid input. Please enter valid numbers.")
                        continue
                case 3:
                    try:
                        angle = float(input("Enter an angle in degrees: "))
                        radians = math.radians(angle)
                        print(f"sin({angle}) = {math.sin(radians):.4f}")
                        print(f"cos({angle}) = {math.cos(radians):.4f}")
                        print(f"tan({angle}) = {math.tan(radians):.4f}")
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
                        continue
                case 4: 
                    print('''Choose a shape:
1. Circle
2. Rectangle
3. Triangle
4. Square
5. Back to Math Menu''')
                    try:
                        shape_choice = int(input("Enter your choice (1-5): "))
                    except ValueError:
                        print("Invalid input. Please enter a valid integer.")
                        continue
                    match shape_choice:
                        case 1:
                            try:
                                radius = float(input("Enter the radius of the circle: "))
                                area = math.pi * radius ** 2
                                print(f"Area of the circle: {area:.2f}")
                            except ValueError:
                                print("Invalid input. Please enter a valid number.")
                                continue
                        case 2:
                            try:
                                length = float(input("Enter the length of the rectangle: "))
                                width = float(input("Enter the width of the rectangle: "))
                                area = length * width
                                print(f"Area of the rectangle: {area:.2f}") 
                            except ValueError:
                                print("Invalid input. Please enter valid numbers.")
                                continue
                        case 3:
                            try:
                                base = float(input("Enter the base of the triangle: "))
                                height = float(input("Enter the height of the triangle: "))
                                area = 0.5 * base * height
                                print(f"Area of the triangle: {area:.2f}")
                            except ValueError:
                                print("Invalid input. Please enter valid numbers.")
                                continue
                        case 4:
                            try:
                                side = float(input("Enter the side length of the square: "))
                                area = side ** 2
                                print(f"Area of the square: {area:.2f}")
                            except ValueError:
                                print("Invalid input. Please enter a valid number.")
                                continue
                        case 5:
                            continue
                        case _:
                            print("Invalid choice. Please try again.")
                case 5:
                    continue
                case _:
                    print("Invalid choice. Please try again.")
        case 3:
            print('''Random Data Generation:
1. Generate a random number
2. Generate Random List
3. Create a random password
4. Generate Random OTP
5. Back to Main Menu''')
            try:
                rand_choice = int(input("Enter your choice (1-5): "))
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 5.")
                continue
            match rand_choice:
                case 1:
                    lower = int(input("Enter the lower bound: "))
                    upper = int(input("Enter the upper bound: "))
                    print(f"Random number between {lower} and {upper}: {random.randint(lower, upper)}")
                case 2:
                    size = int(input("Enter the size of the list: "))
                    lower = int(input("Enter the lower bound for list values: "))
                    upper = int(input("Enter the upper bound for list values: "))
                    rand_list = [random.randint(lower, upper) for _ in range(size)]
                    print(f"Random List: {rand_list}")
                case 3:
                    length = int(input("Enter desired password length: "))
                    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
                    password = ''.join(random.choice(chars) for _ in range(length))
                    print(f"Generated Password: {password}")
                case 4:
                    otp_length = int(input("Enter OTP length: "))
                    otp = ''.join(random.choice("0123456789") for _ in range(otp_length))
                    print(f"Generated OTP: {otp}")
                case 5:
                    continue
                case _:
                    print("Invalid choice. Please try again.")
        case 4:
            print("Generate Unique Identifiers (UUID): ")
            print(f"Generated UUID: {uuid.uuid4()}")
        case 5:
            print('''File Operations:
1. Create a new file
2. Write to a file
3. Read from a file
4. Append to a file
5. Back to Main Menu''')
            file_choice = int(input("Enter your choice (1-5): "))
            match file_choice:
                case 1:
                    filename = input("Enter the name of the file to create: ")
                    try:
                        with open(filename, "x"):
                            print(filename)
                    except Exception as e:
                        print(f"file is not created:{e}")
                    else:
                        print(f'file{filename} created successfully')
                case 2:
                    filename = input("Enter the name of the file to write to: ")
                    data = input("Enter the data to write: ")
                    try:
                        with open(filename, "w") as f:
                            f.write(data)
                    except Exception as e:
                        print(f"data could not be written:{e}")
                    else:
                        print("data written to file successfully")
                case 3:
                    filename = input("Enter the name of the file to read from: ")
                    try:
                        with open(filename, "r") as f:
                            data = f.read()
                    except Exception as e:
                        print(f"file could not be read:{e}")
                    else:
                        print(f"---------start-------\n{data}\n----------end----------") 
                case 4:
                    filename = input("Enter the name of the file to append to: ")
                    try:
                        with open(filename, "a") as f:
                            data = input("Enter the data to append: ")
                            f.write("\n" + data)
                    except Exception as e:
                        print(f"The file could not be appended: {e}")
                    else:
                        print(f"Data appended to the {filename} successfully.")
                case 5:
                    continue
                case _:
                    print("Invalid choice. Please Try Again")
        case 6:
            print("Explore Module Attributes")
            mod_name = input("Enter module name to explore: ")
            try:
                imp_module = importlib.import_module(mod_name)
                attributes = dir(imp_module)
            except Exception as e:
                print(f"{mod_name} not found, Please Try again")
            else:
                print(f"Available attributes in {mod_name}: {attributes}")
        case 7:
            print("======================================")
            print("Thankyou for using the Multi Utility Toolkit!")
            print("======================================")
            break
        case _:
            print("Invalid choice. Please Try again.")



            
