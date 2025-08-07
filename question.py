"""
ASSIGNMENT: Login and Registration Portal System

OBJECTIVE:
Create a simple command-line user management system that allows/prompts users to register new accounts, 
login to existing accounts, and optionally verify their accounts for a fee.

REQUIREMENTS:

1. SYSTEM SETUP:
   - Create a verification cost of 1500 (stored in a variable)
   - Initialize an empty variable "users_db" to store user data for all users
   - Display a welcome portal with clear instructions (provided in code below)

2. MAIN MENU:
   - Present users with a formatted welcome message showing available commands
   - Accept user input for either "login" or "register" (case-insensitive)
   - Handle invalid commands with appropriate error messages

3. REGISTRATION FUNCTIONALITY:
   - Prompt user for username, password, and initial balance
   - Check if username already exists in "users_db" (prevent duplicates)
   - Store new user with the following data structure:
     * username (string)
     * password (string)
     * balance (float)
     * is_verified (boolean, default: False)
   - Display success message and user information after creation

4. VERIFICATION SYSTEM (Post-Registration):
   - After successful registration, offer optional account verification
   - Show verification cost and prompt user for yes/no decision
   - If user chooses "yes":
     * Check if user has sufficient balance
     * If sufficient: deduct verification cost and set is_verified to True
     * If insufficient: display error message with current balance and required amount
   - Regardless of verification choice (whether the user wishes to verify or not), display "Login successful!" and user info

5. LOGIN FUNCTIONALITY:
   - Prompt user for username and password
   - Validate that username exists in the system
   - Verify password matches stored password
   - Display appropriate success or error messages:
     * Success: "login successful!" + user information
     * Username not found: f"user {username} does not exists"
     * Wrong password: f"password mismatch for {username}"

6. DATA STRUCTURE:
   Each user should have the following details:

    -> "username"
    -> "password"
    -> "balance"
    -> "is_verified"
   

7. OUTPUT FORMATTING:
   - Include clear command instructions
   - Display user information after successful operations

TECHNICAL REQUIREMENTS:
- Use appropriate data types (string, float, boolean, dict, list)
- Implement proper input validation
- Use preferred data type you think can handle storage of user details and users_db
- Handle case-insensitive input where appropriate
- Use conditional statements for flow control
- Implement proper error handling for edge cases

EXPECTED BEHAVIOR EXAMPLES:

Registration Flow:
1. User selects "register"
2. Creates username, password, enters balance
3. System confirms creation and shows user data
4. System offers verification option
5. User can accept/decline verification
6. System processes verification (if chosen) and shows final status

Login Flow:
1. User selects "login" 
2. Enters existing username and password
3. System validates credentials
4. Shows success message with user data OR appropriate error message

ERROR CASES TO HANDLE:
- Duplicate username registration
- Login with non-existent username
- Login with incorrect password  
- Insufficient balance for verification
- Invalid menu commands

STARTER CODE STRUCTURE:
- Initialize verification_amount variable
- Create empty users_db (use your preferred data type choice based on your thought)
- Build registration and login conditions
- Add verification system logic

This assignment tests your understanding of:
- Data types and data structures
- User input handling and validation
- Conditional logic and flow control
- String manipulation and formatting
- Basic error handling
- Program organization and user experience design
"""

# TODO: Implement the login and registration portal system based on the requirements above

verification = 1500
users_db = {"tosin": {'password': '0331', 'balance': 1700.0, 'is_verified': False}}
# Initialize user database with appropraite data-type

output = """
   *---------------------------------------*
   |      Login and Register Portal        |
   |   ________________________________    |
   |  commands:                            |
   |   enter "login" to login              |
   |   enter "register" to register        |
   *---------------------------------------*

"""
command = input(output)

# Your implementation here...

command = command.lower()
if command == "login":
	username = input("Enter your username: \n")
	if username in users_db:
		password = (input("Enter your password: \n"))
		if password == users_db[username]['password']:
			print("You have logged in successfully!")
		else:
			print("Wrong password, Retry Login!")
		if users_db[username]["is_verified"] == True:
			balance = users_db[username]["balance"]
			print(f"Welcome {username}, your balance is {balance} and you are verified!")
		else:
			is_verified = input("You are not yet verified. Would you like to verify, Y/N: ")
			if is_verified == "Y":
				if users_db[username]["balance"] >= 1500:
					print("You have successfully being verified!")
					users_db[username]['is_verified'] = True
					print(users_db[username]) 
				else:
					print("Insufficient balance, top up and try again later!")
			else:
				print(users_db[username])


if command == "register":
	username = input("Enter a username: \n")
	if username in users_db:
		print("This username already exists, try another unique username!")
	else:
		password = input("Enter a password: \n")
		balance = float(input("Enter your starting balance e.g. 1000: \n"))
		is_verified = False
		
		users_db[username] = {'password': password, 'balance': balance, 'is_verified': is_verified}
		
		print(users_db[username])
		is_verified = input("You are not yet verified. Would you like to verify, Y/N: ")
		if is_verified == "Y":
			if users_db[username]["balance"] >= 1500:
				print("You have successfully being verified!")
				users_db[username]['is_verified'] = True
				print(users_db[username]) 
			else:
				print("Insufficient balance, top up and try again later!")
		else:
			print(users_db[username])


  


