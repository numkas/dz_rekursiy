def count_routes(n, blocked):
    if n == 0:
        return 1
    if n < 0:
        return 0
    if n in blocked:
        return 0
    #По подскаске с выше этими тремя штуками мы считаем все пути которые возможны
    a1 = count_routes(n - 1, blocked)#Тут мы считаем путь если последний шаг был единиа и давай по рекурсии бегать
    a2 = count_routes(n - 2, blocked)#Тут аналогично только если последний шаг 2
    a3 = count_routes(n - 3, blocked)#И тута если 3 
    b = a1 + a2 + a3#Тут мы считаем общее количество путей которое мы получили
    return b
print(count_routes(3, []))
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))
print(count_routes(0, []))
#Убедительная просьба в следующий раз давайье пожалуйста чтонибудь попроще :)