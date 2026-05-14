def gen_rolling_number(first_value, mul, limit=100):
    value = [first_value]
    result = []
    retenu = 0
    for _ in range(limit):
        if result and retenu == 0 and result[-1] == first_value:
            break
        prod = value[-1] * mul + retenu
        num = prod % 10
        retenu = prod // 10
        result.append(num)
        value.append(num)
    return ''.join(map(str, value[::-1][1:])), ''.join(map(str, result[::-1])) , len(result)

mul = 10
for i in range (1 , 10):
    print(f"Pour {i} avec mul={mul} on a {gen_rolling_number(i, mul)}")