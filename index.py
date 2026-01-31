
# name = input("your name: ")
# career = input("your career: ")
# hometown = input("your hometown: ")
# address = input("your address: ")
# course = input("your course: ")
# print("My name is "+name+",I am a "+career+",I am from "+hometown+",I live in "+address+",I currently enrolled in "+course+". Thank you")
# print(f"My name is {name}.I am a {career}.I am from {hometown}.I live in {address}.I currently enrolled in {course}. Thank you")
# print("My name is", name, ". I am a", career, "I am from",hometown,". I live in",address,". I currently enrolled in",course, "Thank you")

# val = int(input('your number: '))
# if val % 3 == 0 and val % 5 == 0:
#     print('fizzbuzz')
# elif val % 3 == 0:
#     print('fizz')
# elif val % 5 == 0:
#     print('buzz')
# else:
#     print('odd')

ussd = input('USSD code: ')
if ussd == '*121#':
        print('''
            1. TopDeal4ME
            2. Data4ME
            3. VAS4ME
            4. SmartData
            ''')
        choice = input('choice: ')
        if choice == '1':
            print('''
                1.Get 112GB for N18,000
                2.Exit
            ''')
            choice2 = input('choice: ')
            if choice2 == '1':
                print('''
                Enjoy 75GB + EXTRA data bonus at N18,000. Data is valid for 30 days. No bonus on autorenewal.
                1.Activate
                2.Exit
                ''')
            elif choice2 == '2':
                print("Bye Bye")
        elif choice == '2':
            print('''
            1.Get 54GB for N11,000
            2.Exit
            ''')
            choice3 = input('choice: ')
            if choice3 == '1':
                print('''
                Enjoy 54GB at N11,000. You get 36GB + EXTRA 18GB data bonus. Data is valid for 30 days.
                1.Activate
                2.Exit
                ''')
            elif choice3 == '2':
                print("Bye Bye")
        elif choice == '3':
            print('''
            1.Unlock Cash and Airtime now
            2.Drive Home a Car and Win Cash
            ''')
            choice4 = input('choice: ')
            if choice4 == '1':
                print('''
                N150 could change your life! Win up to N5M cash and airtime. Play TODAY with auto-renewal. T and C apply.
                1.Proceed
                2.Exit
                ''')
            elif choice4 == '2':
                print('''
                Drive home a new car and win loads of Airtime. Play Trivia for N150 daily with auto-renewal. T and C apply.
                1.Proceed
                2.Exit
                ''')
        elif choice == '4':
            print('''
            1.1 Day Offer
            2.7 Days Offer
            3.30 Days offer
            4.Exit
            ''')
            choice5 = input('choice: ')
            if choice5 == '1':
                print('''
                1.NGN1000 for 4.5GB
                2.Exit
                ''')
                choice6 = input('choice: ')
                if choice6 == '1':
                    print('''
                    You will be charged N1000 for the purchase of 4.5GB 1 Day plan. To proceed:
                    1.Accept
                    2.Exit
                    ''')
                elif choice6 == '2':
                    print('Bye Bye')
            elif choice5 == '2':
                print('''
                1.NGN3500 for 15GB
                2.Exit
                ''')
                choice7 = input('choice: ')
                if choice7 == '1':
                    print('''
                    You will be charged N3500 for the purchase of 15GB 7 Days plan. To proceed:
                    1.Accept
                    2.Exit                  
                    ''')
                elif choice7 == '2':
                    print('Bye Bye')
        elif choice5 == '3':
            print('''
            1.NGN12000 for 56GB
            2.Exit
            ''')
            choice8 = input('choice8: ')
            if choice8 == '1':
                print('''
                You will be charged N12000 for the purchase of 56GB 30 Days plan. To proceed:
                    1.Accept
                    2.Exit
                ''')
            elif choice8 == '2':
                print('Bye Bye')
        elif choice5 == '4':
            print('Bye Bye')
else:
        print('Invalid ussd code.')