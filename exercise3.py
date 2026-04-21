def calculate_sum(n):
    result = 0
    for i in range(1, n+1):
        result += i
    return result

num = 5
print(f"1부터 {num}까지의 합계는 {calculate_sum(num)}입니다.") 
