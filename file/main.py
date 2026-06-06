from pizza.menu_interface import UserMenuFacade, AccessProxy, AdminMenuFacade

if __name__ == "__main__":
    access_proxy = AccessProxy()
    stop_program = False

    while not stop_program:
        log = access_proxy.login()

        if log == 'user':
            user = UserMenuFacade()
            user.show_main_menu()
            user_menu = input('Выберите свой вариант: ').lstrip()

            if user_menu == '1':
                while True:
                    list_pizza = ["Маргарита", "Пепперони", "Гавайская", "4 сыра", "Вегетарианская", "Пользовательская"]
                    user.show_pizza_menu()
                    print('Выберите пиццу или создайте свою')
                    user_pizza = input(
                        'Введите название пиццы или создайте свою(Пользовательская): ').lstrip().capitalize()

                    if user_pizza in list_pizza:
                        user.order_pizza(user_pizza)

                        if user_pizza == 'Пользовательская':
                            user_doughs = user.display_doughs()
                            while True:
                                user_doughs_input = input("Выберите тесто для пиццы: ").lstrip().lower()
                                if user_doughs_input in user_doughs:
                                    print(f'✅ Вы добавили {user_doughs_input}')
                                    user.add_topping(user_doughs_input)
                                    break
                                else:
                                    print(f'❌ Такого варианта нет: {user_doughs_input}')
                                    continue

                            user_sauces = user.display_sauces()
                            while True:
                                user_sauces_input = input("Выберите соус для пиццы: ").lstrip().lower()
                                if user_sauces_input in user_sauces:
                                    print(f'✅ Вы добавили {user_sauces_input}')
                                    user.add_topping(user_sauces_input)
                                    break
                                else:
                                    print(f'❌ Такого варианта нет: {user_sauces_input}')
                                    continue

                        user_topping = input('Добавить топпинг да/нет: ').lstrip().lower()
                        if user_topping == 'да':
                            while True:
                                list_topping = user.display_topping()
                                topping = input("Выберите топпинг: ").lstrip().lower()
                                if topping in list_topping:
                                    print(f'✅ Топинг {topping} был успешно добавлен')
                                    user.add_topping(topping)
                                else:
                                    print(f'❌ Такого топпинга нет: {topping}')
                                    continue

                                new_topping = input('Хотите добавить еще топпинга? да/нет: ').lstrip().lower()
                                if new_topping == 'да':
                                    continue
                                else:
                                    break

                        user_choice = input('Хотите добавить еще пиццу? да/нет: ').lstrip().lower()
                        if user_choice == 'да':
                            continue
                        else:
                            break

                user.show_my_orders()
                user.data_save()
                user.save_check()
                stop_program = True
            else:
                stop_program = True

        elif log == 'admin':
            admin = AdminMenuFacade()
            while True:
                admin.show_main_menu()
                admin_navigation = input("Выберите действие: ").lstrip()

                if admin_navigation == '0':
                    stop_program = True
                    break
                elif admin_navigation == '1':
                    admin.show_pizza_menu()
                elif admin_navigation == '2':
                    while True:
                        list_category = ['тесто', 'соус', 'топпинг', 'пицца']
                        print('Выберите категорию, стоимость которой хотите изменить:')
                        print('тесто, соус, топпинг, пицца')
                        category = input('Введите выбранную категорию: ').lstrip().lower()

                        if category in list_category:
                            if category == 'топпинг':
                                product = admin.display_topping()
                            elif category == 'соус':
                                product = admin.display_sauces()
                            elif category == 'тесто':
                                product = admin.display_doughs()
                            elif category == 'пицца':
                                product = admin.display_pizza()

                            print(product)
                            input_product = input('Выберите товар, цену которого хотите изменить: ').lstrip().lower()

                            if category == 'пицца':
                                input_product = input_product.capitalize()

                            if input_product in product:
                                while True:
                                    try:
                                        new_price = int(input("Введите новую цену: ").lstrip())
                                    except ValueError:
                                        print('❌ Введите число')
                                        continue
                                    else:
                                        admin.change_price(category, input_product, new_price)
                                        break
                            else:
                                print('❌ Такого продукта нет')
                            break
                        else:
                            continue
                elif admin_navigation == '3':
                    admin.show_statistics()
                elif admin_navigation == '4':
                    admin.show_all_orders()
        else:
            while True:
                log_in = input('Продолжите попытку входа? да/нет: ').lstrip().lower()
                if log_in == 'да':
                    break
                elif log_in == 'нет':
                    stop_program = True
                    break
                else:
                    continue


