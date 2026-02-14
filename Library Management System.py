import os
from datetime import timedelta, datetime

base_directory = "C:\\Library"

admin_file = os.path.join(base_directory, "admin.txt")
members_file = os.path.join(base_directory, "members.txt")
librarian_file = os.path.join(base_directory, "librarians.txt")
books_file = os.path.join(base_directory, "books.txt")
loans_file = os.path.join(base_directory, "loans.txt")

def create_file_if_not_exists(file_path):
    if not os.path.exists(file_path):
        with open(file_path, 'w') as file:
            pass
        print(f"File created at {file_path}")

def setup_files():
    if not os.path.exists(base_directory):
        os.makedirs(base_directory)
        print(f"Directory created at {base_directory}")

    required_files = [admin_file, members_file, librarian_file, books_file, loans_file]

    for file_path in required_files:
        create_file_if_not_exists(file_path)

setup_files()

data = {
    "admin.txt": ["admin,00000"],
    "members.txt": [
        "alice_smith,pass123,Alice Smith,30,F,11111,alice.smith@example.com,Kuala Lumpur",
        "bob_jones,pass456,Bob Jones,25,M,222222,bob.jones@example.com,Kuala Lumpur",
        "carol_white,pass789,Carol White,28,F,333333,carol.white@example.com,Kuala Lumpur",
        "david_brown,password1,David Brown,40,M,444444,david.brown@example.com,Kuala Lumpur",
        "emma_thompson,password2,Emma Thompson,22,F,55555,emma.thompson@example.com,Kuala Lumpur",
        "felix_clark,password3,Felix Clark,33,M,66666,felix.clark@example.com,Kuala Lumpur",
        "grace_martin,password4,Grace Martin,29,F,77777,grace.martin@example.com,Kuala Lumpur"
    ],
    "librarians.txt": [
        "librarian01,lib01,John Doe,35,M,999,john.doe@library.com,Kuala Lumpur",
        "librarian02,lib02,Sarah Black,29,F,888,sarah.black@library.com,Kuala Lumpur",
        "librarian03,lib03,Robert Green,42,M,777,robert.green@library.com,Kuala Lumpur",
        "librarian04,lib04,Emily Stone,33,F,666,emily.stone@library.com,Kuala Lumpur",
        "librarian05,lib05,James White,30,M,555,james.white@library.com,Kuala Lumpur"
    ],
    "books.txt": [
        "Pride and Prejudice,Jane Austen,9781986431484,available",
        "1984,George Orwell,9780451524935,available",
        "To Kill a Mockingbird,Harper Lee,9780060935467,loaned",
        "The Great Gatsby,F. Scott Fitzgerald,9780743273565,available",
        "Moby Dick,Herman Melville,9780553213119,available",
        "War and Peace,Leo Tolstoy,9780300060837,available",
        "Ulysses,James Joyce,9780679722762,loaned",
        "The Odyssey,Homer,9780140268867,available",
        "Crime and Punishment,Fyodor Dostoevsky,9780486415871,available",
        "The Catcher in the Rye,J.D. Salinger,9780316769488,available",
        "The Lord of the Rings,J.R.R. Tolkien,9780261103252,loaned",
        "Hamlet,William Shakespeare,9780198328704,available",
        "Great Expectations,Charles Dickens,9780141040363,available",
        "Alice's Adventures in Wonderland,Lewis Carroll,9780141439761,available",
        "Heart of Darkness,Joseph Conrad,9780486264646,available",
        "Frankenstein,Mary Shelley,9780486282114,available",
        "Dracula,Bram Stoker,9780486411095,available",
        "The Hobbit,J.R.R. Tolkien,9780395177112,available",
        "Wuthering Heights,Emily Bronte,9780553212587,available",
        "The Adventures of Sherlock Holmes,Arthur Conan Doyle,9780553212419,available",
    ],
    "loans.txt": [
        "alice_smith,9780060935467,2023-09-01,2023-09-15",
        "david_brown,9780679722762,2023-09-05,2023-09-19",
        "mia_robertson,9780261103252,2023-09-10,2023-09-24",
        "nathan_carter,9780679732761,2023-09-12,2023-09-26",
    ],
}

def normalize_whitespace(line):
    return ' '.join(line.strip().split())

def preload_data():
    if not os.path.exists(base_directory):
        os.makedirs(base_directory)

    for file_name, required_data in data.items():
        file_path = os.path.join(base_directory, file_name)
        normalized_required_data = {normalize_whitespace(line) for line in required_data}

        if not os.path.exists(file_path):
            with open(file_path, 'w') as file:
                for line in normalized_required_data:
                    file.write(line + '\n')
            print(f"File created and data written to {file_name}")

        else:
            if os.path.getsize(file_path) == 0:
                with open(file_path, 'w') as file:
                    for line in normalized_required_data:
                        file.write(line + '\n')
                print(f"Data written to empty file {file_name}.")
                continue

            with open(file_path, 'r') as file:
                current_data = {normalize_whitespace(line) for line in file if line.strip()}

            if current_data != normalized_required_data:
                with open(file_path, 'w') as file:
                    for line in normalized_required_data:
                        file.write(line + '\n')
                print(f"File {file_name} overwritten with normalized required data.")
            else:
                print(f"{file_name} already contains all required data, skipping write.")

def validate_credentials(username, password, user_type):
    filename = ""
    if user_type == "admin":
        filename = os.path.join(base_directory, "admin.txt")
    if user_type == "librarian":
        filename = os.path.join(base_directory, "librarians.txt")
    if user_type == "member":
        filename = os.path.join(base_directory, "members.txt")

    try:
        with open(filename, 'r') as file:
            for line in file:
                credentials = line.strip().split(',')

                if len(credentials) >= 2:
                    stored_username = credentials[0]
                    stored_password = credentials[1]

                    if stored_username == username and stored_password == password:
                        print(f"Login successfull for: {username}")
                        return True

            print("Username or password is incorrect!")
            return False

    except FileNotFoundError:
        print(f"{filename} does not exist")
        return False

def main_menu():
    while True:
        print("---------------------------------------------------------")
        print("                WELCOME TO THE LIBRARY                   ")
        print("---------------------------------------------------------")
        print("Choose an option: ")
        print("1. Admin Login")
        print("2. Librarian Login")
        print("3. Member Login")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            user_login('admin')
        elif choice == '2':
            user_login('librarian')
        elif choice == '3':
            user_login('member')
        elif choice == '4':
            print('''
        (\_/)   \___/
        (- -)  \(^o^)/
        (> <)  <( Thanks for visiting! Have a book-tastic day! )
            ''')
            break
        else:
            print("Invalid choice. Please enter 1,2,3 or 4.")

def admin_menu():
    while True:
        print("\n---------------------------------------------------------")
        print("                    -- ADMIN PAGE --                     ")
        print("---------------------------------------------------------")
        print('''
i.   member information management
ii.  libarian information management
iii. edit admin information
iv.  logout
            ''')
        choice = input('enter option(i/ii/iii/iv): ')
        if choice == 'i':
            menu.mim()
        elif choice == 'ii':
            menu.lim()
        elif choice == 'iii':
            menu.eai()
        elif choice == 'iv':
            main_menu()
            break
        else:
            print('please enter i/ii/iii/iv')

def librarian_menu():
    while True:
        print("\nLibrarian Menu:")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Edit Book")
        print("5. Remove Book")
        print("6. Loan Book")
        print("7. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            edit_book()
        elif choice == '5':
            remove_book()
        elif choice == '6':
            loan_book()
        elif choice == '7':
            print("Loggin out...")
            break
        else:
            print("Invalid choice! Please select a valid option.")

def member_menu(username):
    global current_user
    current_user = username
    while True:
        print("\nAvailable actions for Library Member:")
        print("1. View current loaned books")
        print("2. Update profile information")
        print("3. Search book catalog")
        print("4. Logout")

        action = input('Choose an action (1-4): ').strip()

        if action == '1':
            view_loaned_books()
        elif action == '2':
            new_name = input("Enter new name (leave blank to keep current): ")
            new_email = input("Enter new email (leave blank to keep current): ")
            update_profile(new_name if new_name else None, new_email if new_email else None)
        elif action == '3':
            title = input("Enter the title of the book to search: ")
            search_book_catalog(title)
        elif action == '4':
            print("Logging out...")
            break
        else:
            print('Invalid command. Please choose a valid option.')

def user_login(user_type):
    print(f"\n{user_type} Login")

    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if validate_credentials(username, password, user_type):
            print(f"*** Welcome {username}! ***")
            if user_type == 'admin':
                admin_menu()
            elif user_type == 'librarian':
                librarian_menu()
            elif user_type == 'member':
                member_menu(username)
            return

        else:
            attempts += 1
            print(f"Invalid username or password. Attempts remaining: {max_attempts - attempts}")

    print("You have reached your login limit. Returning to main menu...")
    main_menu()

def list_to_dic():
    global admin_dic, member_dic, librarian_dic
    admin_count = 0
    admin_dic = {}
    with open(admin_file, 'r') as af:
        admin_information = af.read().replace('\n', ',').split(',')
        admin_length = len(admin_information)
    while admin_count < (admin_length - 1):
        admin_dic[admin_information[admin_count]] = admin_information[admin_count + 1]
        admin_count += 2

    member_count = 0
    member_dic = {}
    with open(members_file, 'r') as mf:
        member_information = mf.read().replace('\n', ',').split(',')
        member_length = len(member_information)
    while member_count < (member_length - 1):
        if member_count == 0 or member_count % 8 == 0:
            member_dic[member_information[member_count]] = member_information[member_count + 1]
            member_dic[member_information[member_count] + '_name'] = member_information[member_count + 2]
            member_dic[member_information[member_count] + '_age'] = member_information[member_count + 3]
            member_dic[member_information[member_count] + '_gender'] = member_information[member_count + 4]
            member_dic[member_information[member_count] + '_contact_number'] = member_information[member_count + 5]
            member_dic[member_information[member_count] + '_mail'] = member_information[member_count + 6]
            member_dic[member_information[member_count] + '_address'] = member_information[member_count + 7]
            member_count += 8

    librarian_count = 0
    librarian_dic = {}
    with open(librarian_file, 'r') as mf:
        librarian_information = mf.read().replace('\n', ',').split(',')
        librarian_length = len(librarian_information)

    while librarian_count < (librarian_length - 1):
        if librarian_count == 0 or librarian_count % 8 == 0:
            librarian_dic[librarian_information[librarian_count]] = librarian_information[librarian_count + 1]
            librarian_dic[librarian_information[librarian_count] + '_name'] = librarian_information[librarian_count + 2]
            librarian_dic[librarian_information[librarian_count] + '_age'] = librarian_information[librarian_count + 3]
            librarian_dic[librarian_information[librarian_count] + '_gender'] = librarian_information[librarian_count + 4]
            librarian_dic[librarian_information[librarian_count] + '_contact_number'] = librarian_information[librarian_count + 5]
            librarian_dic[librarian_information[librarian_count] + '_mail'] = librarian_information[librarian_count + 6]
            librarian_dic[librarian_information[librarian_count] + '_address'] = librarian_information[librarian_count + 7]
            librarian_count += 8

def save():
    global admin_list, member_list, librarian_list
    with open(admin_file, 'w') as af:
        af.write(admin_list[0])
    with open(members_file, 'w') as mf:
        mf.write(member_list[0])
    with open(librarian_file, 'w') as lf:
        lf.write(librarian_list[0])

    with open(admin_file, 'a') as af:
        count = 1
        while count < len(admin_list):
            if count % 8 == 0:
                af.write('\n' + admin_list[count])
                count += 1
            else:
                af.write(',' + admin_list[count])
                count += 1

    with open(members_file, 'a') as mf:
        count = 1
        while count < len(member_list):
            if count % 8 == 0:
                mf.write('\n' + member_list[count])
                count += 1
            else:
                mf.write(',' + member_list[count])
                count += 1

    with open(librarian_file, 'a') as lf:
        count = 1
        while count < len(librarian_list):
            if count % 8 == 0:
                lf.write('\n' + librarian_list[count])
                count += 1
            else:
                lf.write(',' + librarian_list[count])
                count += 1

def dic_to_list():
    global admin_list, member_list, librarian_list
    admin_list = []
    for i, ii in admin_dic.items():
        admin_list.append(i)
        admin_list.append(ii)

    member_list = []
    member_keys = list(member_dic.keys())
    member_values = list(member_dic.values())
    ml_count = 0
    ml_length = len(member_dic)

    while ml_count < ml_length:
        if ml_count == 0 or ml_count % 7 == 0:
            member_list.append(member_keys[ml_count])
            member_list.append(member_values[ml_count])
            ml_count += 1
        else:
            member_list.append(member_values[ml_count])
            ml_count += 1

    librarian_list = []
    librarian_keys = list(librarian_dic.keys())
    librarian_values = list(librarian_dic.values())
    ll_count = 0
    ll_length = len(librarian_dic)

    while ll_count < ll_length:
        if ll_count == 0 or ll_count % 7 == 0:
            librarian_list.append(librarian_keys[ll_count])
            librarian_list.append(librarian_values[ll_count])
            ll_count += 1
        else:
            librarian_list.append(librarian_values[ll_count])
            ll_count += 1

class menu:
    def mim():
        print('''
i.   Add new member information
ii.  View all member information
iii. Search member information
iv.  Edit member information
v.   Remove member
vi.  Back to previous page
        ''')
        choice = input('enter option (i/ii/iii/iv/v/vi): ')
        if choice == 'i':
            member.add()
        elif choice == 'ii':
            member.view()
        elif choice == 'iii':
            member.search()
        elif choice == 'iv':
            member.edit()
        elif choice == 'v':
            member.remove()
        elif choice == 'vi':
            member.back()
        else:
            print('please enter i/ii/iii/iv/v/vi')
            menu.mim()

    def lim():
        print('''
i.   Add new librarian
ii.  View all librarians
iii. Search for librarian information
iv.  Edit librarian information
v.   Remove librarian
vi.  Back to previous page
        ''')
        choice = input('enter option (i/ii/iii/iv/v): ')
        if choice == 'i':
            librarian.add()
        elif choice == 'ii':
            list_to_dic()
            librarian.view()
        elif choice == 'iii':
            librarian.search()
        elif choice == 'iv':
            librarian.edit()
        elif choice == 'v':
            librarian.remove()
        elif choice == 'vi':
            librarian.back()
        else:
            print('please enter i/ii/iii/iv/v/vi')
            menu.lim()

    def eai():
        print('''
i.   edit account name
ii.  edit password
iii. back to previous page
        ''')
        choice = input('enter option (i/ii/iii): ')
        if choice == 'i':
            admin.name()
        elif choice == 'ii':
            admin.password()
        elif choice == 'iii':
            admin.back()
        else:
            print('please enter i/ii/iii')
            menu.eai()

class member:
    def add():
        while True:
            list_to_dic()
            choice = input('do you want to add a member(y/n): ')
            if choice == 'y':
                new_member_acc = input('create new member account name: ')
                new_member_pas = input('create new member password: ')
                new_member_con_pas = input('enter new member password again to confirm: ')
                if new_member_acc not in member_dic and new_member_pas not in member_dic and new_member_con_pas == new_member_pas and len(new_member_pas) > 5:
                    member_dic[new_member_acc] = new_member_pas
                    member_dic.update({new_member_acc + '_name': '', new_member_acc + '_age': '', new_member_acc + '_gender': '', new_member_acc + '_contact_number': '', new_member_acc + '_mail': '', new_member_acc + '_address': ''})
                    dic_to_list()
                    save()
                elif new_member_con_pas != new_member_pas:
                    print('confirm password different from new member password')
                elif len(new_member_pas) < 5:
                    print('password too short, minimum 5 characters')
                else:
                    print('account name exist')
            elif choice == 'n':
                menu.mim()
                break
            else:
                print('please enter y or n')

    def view():
        list_to_dic()
        count = 0
        keys = list(member_dic.keys())
        values = list(member_dic.values())
        while count < len(member_dic):
            print(keys[count], ': ', values[count])
            count += 1
        menu.mim()

    def search():
        list_to_dic()
        search = input('search: ')
        search_list = []
        for i in member_dic.items():
            if search.lower() in str(i).lower():
                search_list.append(i)

        if len(search_list) == 0:
            print('account name not exist')
            menu.mim()
        else:
            for i in search_list:
                print(i)
            menu.mim()

    def edit():
        while True:
            list_to_dic()
            choice = input('do you want to edit a member information(y/n): ')
            if choice == 'y':
                print('''
i.    account name
ii.   account password
iii.  name
iv.   age
v.    gender
vi.   mail
vii.  address
viii. cancel
''')
                choice = input('enter your edit object(i/ii/iii/iv/v/vi/vii/viii): ')
                if choice == 'i':
                    member.editi()
                elif choice == 'ii':
                    member.editii()
                elif choice == 'iii':
                    member.editiii()
                elif choice == 'iv':
                    member.editiv()
                elif choice == 'v':
                    member.editv()
                elif choice == 'v':
                    member.editvi()
                elif choice == 'vi':
                    member.editvii()
                elif choice == 'vii':
                    member.editviii()
            elif choice == 'n':
                menu.mim()
                break
            else:
                print('please enter y or n')

    def remove():
        while True:
            list_to_dic()
            choice = input('do you want to delete a member(y/n): ')
            if choice == 'y':
                del_member = input('enter member account name to delete it: ')
                if del_member in member_dic:
                    member_dic.pop(del_member)
                    member_dic.pop(del_member + '_name')
                    member_dic.pop(del_member + '_age')
                    member_dic.pop(del_member + '_gender')
                    member_dic.pop(del_member + '_contact_number')
                    member_dic.pop(del_member + '_mail')
                    member_dic.pop(del_member + '_address')
                    dic_to_list()
                    save()
                else:
                    print('account name not exist')
            elif choice == 'n':
                menu.mim()
                break
            else:
                print('please enter y or n')

    def back():
        admin_menu()

    def editi():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            password = member_dic[member_acc_name]
            name = member_dic[member_acc_name + '_name']
            age = member_dic[member_acc_name + '_age']
            gender = member_dic[member_acc_name + '_gender']
            con_num = member_dic[member_acc_name + '_contact_number']
            mail = member_dic[member_acc_name + '_mail']
            address = member_dic[member_acc_name + '_address']
            change_member_name = input('enter new account name: ')

            if change_member_name not in member_dic:
                member_dic.pop(member_acc_name)
                member_dic.pop(member_acc_name + '_name')
                member_dic.pop(member_acc_name + '_age')
                member_dic.pop(member_acc_name + '_gender')
                member_dic.pop(member_acc_name + '_contact_number')
                member_dic.pop(member_acc_name + '_mail')
                member_dic.pop(member_acc_name + '_address')
                member_dic[change_member_name] = password
                member_dic.update({change_member_name + '_name': name, change_member_name + '_age': age, change_member_name + '_gender': gender, change_member_name + '_contact_number': con_num, change_member_name + '_mail': mail, change_member_name + '_address': address})
                dic_to_list()
                save()
            else:
                print('account name exist')

    def editii():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_pass = input('enter new account password: ')
            confirm_pass = input('enter new password again to confirm: ')
            if confirm_pass == change_member_pass:
                member_dic[member_acc_name] = change_member_pass
                dic_to_list()
                save()
            elif confirm_pass != change_member_pass:
                print('confirm password different from new password')
            elif len(change_member_pass) < 5:
                print('password too short, minimum 5 characters')

    def editiii():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_name = input('enter name: ')
            member_dic[member_acc_name + '_name'] = change_member_name
            dic_to_list()
            save()

    def editiv():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_age = input('enter age: ')
            member_dic[member_acc_name + '_age'] = change_member_age
            dic_to_list()
            save()

    def editv():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_gender = input('enter gender: ')
            member_dic[member_acc_name + '_gender'] = change_member_gender
            dic_to_list()
            save()

    def editvi():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_contact_number = input('enter contact number: ')
            member_dic[member_acc_name + '_contact_number'] = change_member_contact_number
            dic_to_list()
            save()

    def editvii():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_mail = input('enter mail: ')
            member_dic[member_acc_name + '_mail'] = change_member_mail
            dic_to_list()
            save()

    def editviii():
        member_acc_name = input('enter member account: ')
        if member_acc_name not in member_dic:
            print('account name not exist')
        else:
            change_member_address = input('enter address: ')
            member_dic[member_acc_name + '_address'] = change_member_address
            dic_to_list()
            save()
