def make_s(array, s, k):
    a = len(array)
    m = {}

    def pick_sk(i, r_s, r_k):
        if (i, r_s, r_k) in m:
            return m[(i, r_s, r_k)]

        if r_s == 0 and r_k == 0:
            return []

        if i == a or r_k < 0 or r_s < 0:
            return None


        no_pick = pick_sk(i + 1, r_s, r_k)
        if no_pick is not None:
            m[(i, r_s, r_k)] = no_pick
            return no_pick


        do_pick = pick_sk(i + 1, r_s - array[i], r_k - 1)
        if do_pick is not None:
            result = do_pick + [array[i]]
            m[(i, r_s, r_k)] = result
            return result

        m[(i, r_s, r_k)] = None
        return None

    result = pick_sk(0, s, k)
    if result is None:
        return "No"
    else:
        return f"Yes \n اعداد انتخاب شده: {list(reversed(result))}"



while True:
    try:
        n = int(input("لطفا تعداد عناصر آرایه را وارد کنید:\n"))
        if n <= 0:
            print("تعداد عناصر باید بزرگ‌تر از صفر باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا یک عدد صحیح وارد کنید")


while True:
    try:
        arr = list(map(int, input(f"حالا {n} عدد صحیح مثبت وارد کنید (با فاصله):\n").split()))
        if len(arr) != n:
            print("تعداد عدد های وارد شده با عدد اعلام شده مطابقت ندارد")
            continue
        if any(x <= 0 for x in arr):
            print("همه اعداد باید مثبت باشند")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا فقط عدد صحیح وارد کنید")


while True:
    try:
        s = int(input("لطفا مقدار هدف (S) را وارد کنید:\n"))
        if s < 0:
            print("S نمی تواند منفی باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است لطفا یک عدد صحیح وارد کنید")


while True:
    try:
        k = int(input("حالا تعداد اعداد انتخابی (k) را وارد کنید:\n"))
        if k < 1 or k > n:
            print("k باید حداقل 1 و حداکثر برابر n باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا یک عدد صحیح وارد کن")


result = make_s(arr, s, k)
print("نتیجه:", result)
