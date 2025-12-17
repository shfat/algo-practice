def max_dfrnc(array, p, q):
    if q - p == 1:
        return array[q] - array[p], min(array[p], array[q]), max(array[p], array[q])

    mid = (p + q) // 2

    p_result = max_dfrnc(array, p, mid)
    q_result = max_dfrnc(array, mid, q)

    p_max_dfrnc, p_min, p_max = p_result
    q_max_dfrnc, q_min, q_max = q_result

    bet_dfrnc = q_max - p_min
    best_dfrnc = max(p_max_dfrnc, q_max_dfrnc, bet_dfrnc)

    total_min = min(p_min, q_min)
    total_max = max(p_max, q_max)

    return best_dfrnc, total_min, total_max


def f_max_dfrnc(a):
    result, _, _ = max_dfrnc(a, 0, len(a) - 1)
    return result



while True:
    try:
        n = int(input("لطفا تعداد عناصر آرایه را وارد کنید:\n"))
        if n < 0:
            print("تعداد عناصر نمیتواند منفی باشد")
            continue
        if n < 2:
            print("باید حداقل دو عدد برای مقایسه وجود داشته باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا عدد صحیح وارد کنید")

while True:
    try:
        a = list(map(int, input(f"اکنون {n} عدد را با فاصله وارد کنید:\n").split( )))
        if len(a) != n:
            print("تعداد عناصر وارد شده با عدد اعلام شده یکی نیستند")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا فقط عدد صحیح وارد کنید")


x = f_max_dfrnc(a)
print("بیشینه اختلاف بین A[j] و A[i] به شرط j > i برابر است با:")
print(x)
