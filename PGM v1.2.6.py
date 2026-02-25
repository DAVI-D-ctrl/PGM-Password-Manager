"""
PGM - Password Generator Manager
Version: 1.2.6
Author: David Magdy Salib
Phone : 0106 895 1084
Description: CLI Password Manager with JSON persistence.
"""

# ==========================================
#                  MODULES
# ==========================================
import random
import time as tm
import string as st
import json

# ==========================================
#                  GREETING
# ==========================================


tm.sleep(0.4)
print("Welcome to ..... !")
tm.sleep(0.4)
print("🌟-----Password Generator Manager----🌟")
tm.sleep(0.4)
print("""
██████╗   ██████╗  ███╗   ███╗
██╔══██╗ ██╔════╝  ████╗ ████║
██████╔╝ ██║  ███╗ ██╔████╔██║
██╔═══╝  ██║   ██║ ██║╚██╔╝██║
██║      ╚██████╔╝ ██║ ╚═╝ ██║ 
╚═╝       ╚═════╝  ╚═╝     ╚═╝""")
tm.sleep(0.4)
print("-----------v1.2.6--------")

# ==========================================
#                  MEMORY
# =========================================
stored_memory = []
deleted_memory = []
data_file = "pgm_data.json"

# ==========================================
#                  LISTS
# ==========================================
let = st.ascii_letters
sym = st.punctuation
dig = st.digits

categories_list = [
      "Cyber God 👑",
      "Masterpiece 🏆",
      "Legendary 🌌",
      "Elite 🥷",
      "Outstanding ✨",
      "Excellent 🛡️",
      "Very Strong 🌟",
      "Strong 🟢",
      "Good 💪",
      "Okay 👍",
      "Decent ✅",
      "Medium 🟢",
      "Mediocre 🟠",
      "Fair 🟡",
      "Low 🟤",
      "Below Average 🔹",
      "Poor 🟠",
      "Weak ⚠️",
      "Very Weak ☠️",
      "Absolute Trash 💀"  ]

HELP_TEXTS = {
    "help": "Usage: /help <command>\nImportance: Explains a command.",
    "exit": "Usage: /exit\nImportance: Exit the program.",
    "version": "Usage: /version\nImportance: Show version.",
    "own": "Usage: /own\nImportance: Create custom password.",
    "clear": "Usage: /clear\nImportance: Delete all passwords.",
    "restoreall": "Usage: /restoreall\nImportance: Restore all deleted.",
    "generate": "Usage: /generate <number>\nImportance: Generate many passwords.",
    "show": "Usage: /show <memory_type>\nImportance: Show All Passowrds.",
    "stats": "Usage: /stats <memory_type>\nImportance: Show All Stats.",
    "latest": "Usage: /latest <memory_type>\nImportance: Show Latest Generated Password",
    "first": "Usage: /first <memory_type>\nImportance: Show First Generated Password",
    "random": "Usage: /random <memory_type>\nImportance: Pick a Random Password",
    "search": "Usage: /search <label>\nImportance: Search A Password By Its Label",
    "commands": "Usage: /commands\nImportance: Show all commands."
}

# ==========================================
#               FUNCTIONS
# ==========================================

# ======================================================================
#PASSWORD CHECK-1
def password_check(password):
    # Limit max length
    if not 5 <= len(password) <= 25:
       return 0

    length = len(password)
    unique_chars = len(set(password))

    # Score based on length * unique characters
    max_score = 25 * 25  # max possible if length=25 and all unique
    score = (length * unique_chars / max_score) * 100

    # Clamp just in case
    score = max(0, min(100, score))
    return round(score, 2)
    
# ======================================================================
#PASSWORD CATEGORY-2
def password_category(score):
    index = int(score // 5)
    if index >= len(categories_list):
        index = len(categories_list) - 1
    reversed_categories = categories_list[::-1]
    return reversed_categories[index]
     
# ======================================================================
#CALCULATE STATS-3
def calculate_stats(passwords):

    stats = {}
    count = len(passwords)
    stats["count"] = count

    if count == 0:
        stats["average_length"] = 0
        stats["average_score"] = 0
        stats["longest"] = "None"
        stats["shortest"] = "None"
        stats["strongest"] = "None"
        stats["weakest"] = "None"

        for cat in categories_list:
            stats[cat] = 0
        return stats

    lengths = [len(p["password"]) for p in passwords]
    scores = [p["score"] for p in passwords]
    categories = [p["category"] for p in passwords]

    stats["average_length"] = sum(lengths) / count
    stats["average_score"] = sum(scores) / count
    stats["longest"] = max(passwords, key=lambda x: len(x["password"]))["password"]
    stats["shortest"] = min(passwords, key=lambda x: len(x["password"]))["password"]
    stats["strongest"] = max(passwords, key=lambda x: x["score"])["password"]
    stats["weakest"] = min(passwords, key=lambda x: x["score"])["password"]

    for cat in categories_list:
        stats[cat] = categories.count(cat)

    return stats
    
# ======================================================================
#PRINT STATS-4
def print_stats(stats_dict):
    print("Total Passwords:", stats_dict["count"])
    print("Average Length:", stats_dict["average_length"])
    print("Average Score:", stats_dict["average_score"])
    print("Longest Password:", stats_dict["longest"])
    print("Shortest Password:", stats_dict["shortest"])
    print("Strongest Password:", stats_dict["strongest"])
    print("Weakest Password:", stats_dict["weakest"])

    print("\n--- Categories ---")
    for cat in categories_list:
        print(cat, ":", stats_dict[cat])
    
# ======================================================================   
#SAVE PASSWORD-5
def save_password(password, label, saved=True):
    score = password_check(password)
    category = password_category(score)

    data = {
        "password": password,
        "score": score,
        "category": category,
        "label": label
    }

    if saved:
        stored_memory.append(data)
        print("\nPassword Saved Successfully ✅️✅️")
    else:
        deleted_memory.append(data)
        print("\nPassword Deleted Successfully ✅️✅️")
        
# ======================================================================       
#SAVING PASSWORD-6
def saving(password, label):                     
    save = input("\n●●●Do you want to save this password ? (yes/no) : ").lower()
    save_password(password, label, saved=(save == "yes"))
    save_data()
    
# ======================================================================       
#SHOW PASSWORDS-7
def show_passwords(passwords):
    if not passwords:
        print("\nEmpty.")
        return

    for i, data in enumerate(passwords, 1):
        print(f"{i}- {data['password']} | Label: {data['label']}")
        
# ======================================================================
#IS DUPLICATE-8
def is_duplicate(passwords, key, value, case_insensitive=False):
    if case_insensitive:
        value = value.lower()
        return any(p[key].lower() == value for p in passwords)
    return any(p[key] == value for p in passwords)
    
# ======================================================================
#LOADING-9
def loading(amount, loop):
    print("\n")
    for _ in range(loop):
        c = ["●","○","•","°"]
        n = random.choice(c)
        h = random.choice(c)
        w = random.choice(c)
        tm.sleep(0.2)
        print(f"\r{n}{h}{w}Generating {amount} password{n}{h}{w}", end=" ")
    print()
    
# ======================================================================
#LINE-10
def line():
    tm.sleep(0.4)
    print("-------------------------------------------------")
            
# ======================================================================
#GET FROM MEMORY-11
def GFM(memory_type, action):
    passwords = stored_memory if memory_type == "stored" else deleted_memory if memory_type == "deleted" else None

    if passwords is None:
        print(f"\nInvalid memory type '{memory_type}'")
        return

    if not passwords:
       print("Your memory is empty!")
       return

    if action == "first":
        data = passwords[0]
    elif action == "latest":
        data = passwords[-1]
    elif action == "random":
        data = random.choice(passwords)
    else:
        return

    print(f"\nPassword: {data['password']} | Label: {data['label']}")
    
# ======================================================================
#GENERATE SECTION-12
def generate_section(dig_w,let_w,sym_w):
    dig_r = random.choices(dig, k=dig_w)
    let_r = random.choices(let, k=let_w)
    sym_r = random.choices(sym, k=sym_w)
    pas = (dig_r + let_r + sym_r)
    random.shuffle(pas)
    password = "".join(pas)
    
    return password
    
# ======================================================================
#MOVE PASSWORD-13
def move_password(source, target, index):
    data = source.pop(index)
    target.append(data)
    save_data()
  
# ======================================================================
#SLOW PASSWORD-14
def slow_password(name, lene):
    yn = input(f"\nDo you want {name}? (yes/no) : ").lower()

    if yn == "yes":
        try :
            amount = int(input(f"How many {name} do you want? : "))
        except ValueError:
            print("Invalid Input!")
            return None
            
        if amount > lene:
            print("Invalid input !! ❌️")
            return None
        return amount

    elif yn == "no":
        print(f"Done successfully ✅️, no {name}")
        return 0

    else:
        print("Invalid Input !! ❌️")
        return None
           
# ======================================================================
#EXIT-15
def exit_program():
    sure = input("\nAre you sure ? (yes/no) : ").lower()   
    if sure == "yes" :
       tm.sleep(0.4)
       print("Okay Goodbye !!")
       return True
    return False
    
# ======================================================================
#DETAILS SECTION-16
def details_section():
    if not stored_memory:
        print("\nEmpty.")
        return
       
    print("\nYour Stored Passwords Are : ")
    show_passwords(stored_memory)

    try:
        details = int(input("\nChoose password: ")) - 1
        if 0 <= details < len(stored_memory):
            data = stored_memory[details]
            print(f"\nPassword: {data['password']}")
            print(f"Score: {data['score']}%")
            print(f"Category: {data['category']}")
            print(f"Label: {data['label']}")
        else:
            print("Invalid.")
    except ValueError:
        print("Invalid input.")
        return
  
# ======================================================================
#SAVE GENERATED PASSWORD-17
def save_generated_passwords(passwords):
    print("\nChoose An Option:")
    print("1- Save All")
    print("2- Choose which to save")
    print("3- Cancel")

    choice = input("\nEnter a choice (1->3): ")

    if choice == "1":
        for password in passwords:
            label = input(f"Enter label for {password}: ")

            if label_exists(label):
                return

            save_password(password, label)

    elif choice == "2":
        indexes = input("Enter numbers separated by space: ").split()

        for index in indexes:
            if index.isdigit():
                i = int(index) - 1
                if 0 <= i < len(passwords):
                    password = passwords[i]
                    label = input(f"Enter label for {password}: ")

                    if label_exists(label):
                       return

                    save_password(password, label)

    else:
        print("Generation cancelled.")    
  
# ======================================================================
#PASSWORD EXISTS-18
def password_exists(password):
    if is_duplicate(stored_memory, "password", password):
        print("⚠️ Password already exists!")
        return True
    if is_duplicate(deleted_memory, "password", password):
        print("⚠️ Password already deleted!")
        return True
    return False

def label_exists(label):
    if is_duplicate(stored_memory, "label", label, True):
        print("⚠️ Label already exists!")
        return True
    if is_duplicate(deleted_memory, "label", label, True):
        print("⚠️ Label already deleted!")
        return True
    return False     
    
# ======================================================================
#SAVE DATA
def save_data():
    data = {
        "stored": stored_memory,
        "deleted": deleted_memory
    }

    with open(data_file, "w") as file:
        json.dump(data, file, indent=4)

# ======================================================================
#LOAD DATA
def load_data():
    global stored_memory, deleted_memory

    try:
        with open(data_file, "r") as file:
            data = json.load(file)
            stored_memory = data.get("stored", [])
            deleted_memory = data.get("deleted", [])
    except FileNotFoundError:
        stored_memory = []
        deleted_memory = []
        
# ======================================================================
#CLEAR ALL
def clear_all_data():
    confirm = input("Are you sure? This will delete EVERYTHING (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Cancelled.")
        return

    stored_memory.clear()
    deleted_memory.clear()
    save_data()

    print("🔥 All data cleared successfully!")
# ======================================================================
#HANDLE MENU-19
def handle_menu(choice):
    # ======================================================================
    # Choice == 1 , Create Password
    # ======================================================================
    if choice == "1":
        line()
        try:
            lene = int(input("\nHow many digits do you want your password to be? : "))
        except ValueError:
            print("Invalid Input!")
            return None

        if lene > 25:
            print("\nSorry, we can't do a password with more than 25 digits!")
            return None
            
        if lene < 5:
           print("Minimum length is 5.")
           return

        fast = input("\nDo you want to generate fast password? (yes/no) : ").lower()

        if fast == "yes":
            try:
                d = random.randint(1, lene-4)
            except ValueError:
                print("Invalid Input!")
                return None
            l = random.randint(1, lene-d-2)
            s = lene - d - l

            password = generate_section( d, l, s)
            loading(1, 10)
            print(f"\n✔️Your password is {password}")

            if password_exists(password):
                   return

            label = input("Enter This Password Label : ")
            if label_exists(label):
                   return
                   
            saving(password, label)
            return None

        else:
            dig_w = slow_password("numbers",  lene)
            if dig_w is None: return None
            let_w = slow_password("letters",  lene)
            if let_w is None: return None
            sym_w = slow_password("symbols",  lene)
            if sym_w is None: return None

            if dig_w + let_w + sym_w == lene:
                password = generate_section( dig_w, let_w, sym_w)
                loading(1, 10)
                print(f"\n✔️Your password is {password}")

                if password_exists(password):
                   return

                label = input("Enter This Password Label : ")
                if label_exists(label):
                   return

                saving(password, label)
            else:
                tm.sleep(0.1)
                print("\nInvalid input!! Sum of numbers, letters, symbols must equal the length!")
            return None

    # ======================================================================
    # Choice == 2 , View Passwords
    # ======================================================================
    elif choice == "2":
        line()
        print("\nYour Stored Passwords Are:")
        show_passwords(stored_memory)
        return None

    # ======================================================================
    # Choice == 3 , Delete a Password
    # ======================================================================
    elif choice == "3":
        line()
        if not stored_memory:
           print("Your memory is empty!")
           return

        print("\n🔥🔥Your passwords are:")
        show_passwords(stored_memory)

        try:
            dele = int(input("\nEnter the number you want to delete: "))
        except ValueError:
            print("Invalid Input!")
            return None

        if 1 <= dele <= len(stored_memory):
            move_password(stored_memory, deleted_memory, dele-1)
        else:
            print("\nInvalid input!! This number isn't on the list!")
        return None

    # ======================================================================
    # Choice == 4 , Restore a Deleted Password
    # ======================================================================
    elif choice == "4":
        line()
        if not deleted_memory:
           print("Your deleted passwords memory is empty!")
           return
    
        print("\n🔥🔥Your deleted passwords are:")
        show_passwords(deleted_memory)

        try:
            restore = int(input("\nEnter the number you want to restore: "))
        except ValueError:
            print("Invalid Input!")
            return None

        if 1 <= restore <= len(deleted_memory):
            move_password(deleted_memory, stored_memory, restore-1)
        else:
            print("\nInvalid input!! This number isn't on the list!")
        return None

    # ======================================================================
    # Choice == 5 , Check Password
    # ======================================================================
    elif choice == "5":
        line()
        details_section()
        return None

    # ======================================================================
    # Choice == 6 , Show Statistics
    # ======================================================================
    elif choice == "6":
        line()
        tm.sleep(0.4)
        print("\nChoose an option:")
        print("1- Show Stored Password Stats")
        print("2- Show Deleted Password Stats")
        stats = input("\nEnter your choice (1->2) : ")

        if stats == "1":
            if not stored_memory:
               print("Your memory is empty!")
               return
               
            print_stats(calculate_stats(stored_memory))
        elif stats == "2":
            if not deleted_memory:
              print("Your deleted passwords memory is empty!")
              return
           
            print_stats(calculate_stats(deleted_memory))
        else:
            print("\nPlease choose between (1->2)!")
        return None

    # ======================================================================
    # Choice == 7 , Clear All
    # ======================================================================
    elif choice == "7":
        line()
        clear_all_data()

    # ======================================================================
    # Choice == 8 , Exit
    # ======================================================================
    elif choice == "8":
        line()
        if exit_program() :
            return "exit"
        return None

    else:
        line()
        print("Invalid Choice!!❌️ Answer by (1-7)!")
        return None
     
# ======================================================================
#HANDLE COMMANDS-20
def handle_commands(choice):
    command = choice.split()[0].lower()
    # ======================================================================
    # 1- Command == "/exit"
    # ======================================================================
    if command == "/exit":
        line()
        if exit_program():
            return "exit"
        return None

    # ======================================================================
    # 2- Command == "/version"
    # ======================================================================
    elif command == "/version":
        line()
        print("\nPGM v1.2.6")
        return None

    # ======================================================================
    # 3- Command == "/own"
    # ======================================================================
    elif command == "/own":
        line()
        password = input("\nEnter your custom Password : ")
        if len(password) > 25:
            tm.sleep(0.4)
            print("\nSorry but the length of password mustn't be more than 25")
            return None
            
        if len(password) < 5:
           print("Minimum length is 5.")
           return

        if password_exists(password):
           return

        label = input("Enter This Password Label : ")
        if label_exists(label):
           return

        saving(password, label)
        return None

    # ======================================================================
    # 4- Command == "/clear"
    # ======================================================================
    elif command == "/clear":
        line()
        if not stored_memory:
           print("Your memory is empty!")
           return
        sure = input("\nAre you sure? (yes/no): ").lower()
        if sure == "yes":
            deleted_memory.extend(stored_memory)
            stored_memory.clear()
            print("\nAll Passwords Are Deleted")
        elif sure == "no":
            print("\nPasswords are not deleted")
        else:
            print("\nPlease answer by yes or no!")
        return None

    # ======================================================================
    # 5- Command == "/restoreall"
    # ======================================================================
    elif command == "/restoreall":
        line()
        if not deleted_memory:
           print("Your deleted passwords memory is empty!")
           return
        sure = input("\nAre you sure? (yes/no): ").lower()
        if sure == "yes":
            stored_memory.extend(deleted_memory)
            deleted_memory.clear()
            print("\nAll Passwords Are Restored")
        elif sure == "no":
            print("\nPasswords are not restored")
        else:
            print("\nPlease answer by yes or no!")
        return None

    # ======================================================================
    # 6- Command == "/generate <number>"
    # ======================================================================
    elif command.startswith("/generate"):
         line()
         parts = choice.split(maxsplit=1)

         if len(parts) != 2 or not parts[1].isdigit():
             print("\nUsage: /generate <number>")
             return None

         amount = int(parts[1])

         if amount <= 0:
            print("\nNumber must be greater than 0.")
            return None

         if amount > 200:
           print("\nToo big.")
           return None

         loading(amount, amount * 2)

         generated = []

         while len(generated) < amount:
            lene = random.randint(5, 25)
            d = random.randint(1, lene - 4)
            l = random.randint(1, lene - d - 2)
            s = lene - d - l

            password = generate_section(d, l, s)

            if password_exists(password):
              return

            generated.append(password)

         for i, p in enumerate(generated, 1):
            print(f"{i}- {p}")

         save_generated_passwords(generated)
         return None

    # ======================================================================
    # 7- Command == "/search <label_name>"
    # ======================================================================
    elif command.startswith("/search"):
        line()
        parts = choice.split(maxsplit=1)
        if len(parts) != 2:
            print("\nUsage: /search <label>")
            return None
        search = parts[1].strip().lower()
        found = False
        for data in stored_memory:
            if search in data["label"].lower():
                print(f"Password: {data['password']} | Label: {data['label']}")
                found = True
        if not found:
            print("No matching label found.")
        return None

    # ======================================================================
    # 8- Command == "/show <memory_type>"
    # ======================================================================
    elif command.startswith("/show"):
        line()
        parts = choice.split(maxsplit=1)
        if len(parts) != 2:
            print("\nUsage: /show <memory_type>")
            return None
        memory_type = parts[1].strip().lower()
        if memory_type == "stored":
            line()
            show_passwords(stored_memory)
        elif memory_type == "deleted":
            line()
            show_passwords(deleted_memory)
        else:
            print(f"\n'/show' command has no attribute called '{memory_type}'")
        return None

    # ======================================================================
    # 9- Command == "/stats <memory_type>"
    # ======================================================================
    elif command.startswith("/stats"):
        line()
        parts = choice.split(maxsplit=1)
        if len(parts) != 2:
            print("\nUsage: /stats <memory_type>")
            return None
        memory_type = parts[1].strip().lower()
        if memory_type == "stored":
            if not stored_memory:
               print("Your memory is empty!")
               return
            print_stats(calculate_stats(stored_memory))
        elif memory_type == "deleted":
            if not deleted_memory:
               print("Your deleted passwords memory is empty!")
               return
            print_stats(calculate_stats(deleted_memory))
        else:
            print(f"\n'/stats' command has no attribute called '{memory_type}'")
        return None

    # ======================================================================
    # 10-11-12- Command == "/latest, /first, /random <memory_type>"
    # ======================================================================
    elif command.split()[0] in ("/latest", "/first", "/random"):
        line()
        parts = choice.split(maxsplit=1)
        if len(parts) != 2:
           print(f"Usage: {parts[0]} <memory_type>")
           return
        action = parts[0][1:]
        GFM(parts[1].strip().lower(), action)
        return

    # ======================================================================
    # 13- Command == "/help <command>"
    # ======================================================================
    elif command.startswith("/help"):
        line()
        parts = choice.split(maxsplit=1)
        if len(parts) != 2:
            print("Usage: /help <command>")
            return None
        cmd = parts[1].strip().lower()
        if cmd in HELP_TEXTS:
            print(f"\n===/{cmd} command===\n{HELP_TEXTS[cmd]}")
        else:
            print("Unknown command!")
        return None

    # ======================================================================
    # 14- Command == "/commands"
    # ======================================================================
    elif command.startswith("/commands"):
        line()
        print("\n===Commands Are : ===")
        print("""
1-/exit
2-/version
3-/own
4-/clear
5-/restoreall
6-/generate <number>
7-/search <label_name>
8-/show <memory_type>
9-/stats <memory_type>
10-/first <memory_type>
11-/latest <memory_type>
12-/random <memory_type>
13-/help <command>
14-/commands""")
        return None

    # ======================================================================
    # ELSE
    # ======================================================================
    else:
        line()
        print("\nThis command isn't on the list!")
        return None
             
# ==========================================================================================
#                                   MAIN LOOP
# ==========================================================================================
load_data()
while True :
    
    # ==========================================
    #                  Options
    # ==========================================
    line()
    tm.sleep(0.4)
    print(f"Stored Passwords : {len(stored_memory)}    ❤️‍🔥👌")
    print(f"Deleted Passwords : {len(deleted_memory)}    ❤️‍🔥👌")
    tm.sleep(0.2)
    print("\nChoose an option🥇 : ")
    tm.sleep(0.2)
    print("""
1- Create a Password ➕️
2- View your passwords 🪟
3- Delete a password ❌️
4- Restore a deleted password 🔙
5- Check password strength 🔆
6- Show statistics 〽️
7- Clear All !
8- Exit 🚪
""")
    tm.sleep(0.2)
    print("\nType '/help <command>' to get help about command")
    print("Type '/commands' to know all commands")
    choice = input("\nPGM> ")    
      
    if choice.startswith("/") :
       if handle_commands(choice) == "exit":
          save_data()
          break
                  
    elif choice in "12345678":
       if handle_menu(choice) == "exit":
           save_data()
           break
 
    else :
        line()    
        print("Invalid Choice !!❌️, answer by (1-7) !")
        continue   