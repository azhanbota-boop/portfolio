# Қарапайым калькулятор

print("Калькуляторға қош келдің!")

while True:
    print("\nОперация таңда:")
    print("1 - Қосу (+)")
    print("2 - Азайту (-)")
    print("3 - Көбейту (*)")
    print("4 - Бөлу (/)")

    choice = input("Таңда (1/2/3/4): ")

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Бірінші сан: "))
        num2 = float(input("Екінші сан: "))

        if choice == '1':
            print("Нәтиже:", num1 + num2)

        elif choice == '2':
            print("Нәтиже:", num1 - num2)

        elif choice == '3':
            print("Нәтиже:", num1 * num2)

        elif choice == '4':
            if num2 == 0:
                print("Қате: 0-ге бөлуге болмайды!")
            else:
                print("Нәтиже:", num1 / num2)

    else:
        print("Қате таңдау!")

    again = input("\nҚайта есептейсің бе? (иә/жоқ): ")
    if again.lower() != 'иә':
        print("Бағдарлама аяқталды.")
        break