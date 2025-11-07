import math
import random
from math import gcd

def shor_factor(N):
    """간단한 쇼어 알고리즘 시뮬레이터"""
    
    # 1️⃣ N이 짝수면 바로 인수 반환
    if N % 2 == 0:
        return 2
    
    # 2️⃣ 랜덤하게 a 선택 (1 < a < N)
    a = random.randrange(2, N)
    print(f"선택된 a = {a}")
    
    # 3️⃣ gcd(a, N) 확인
    g = gcd(a, N)
    if g > 1:
        return g  # 이미 약수 찾음
    
    # 4️⃣ 주기 r 찾기 (f(x) = a^x mod N)
    r = 1
    while pow(a, r, N) != 1:
        r += 1
        if r > N:  # 안전장치
            return None
    
    print(f"주기 r = {r}")
    
    # 5️⃣ r이 홀수면 실패
    if r % 2 != 0:
        print("r이 홀수 → 다시 시도 필요")
        return None
    
    # 6️⃣ a^(r/2) 계산
    ar2 = pow(a, r // 2, N)
    
    # 7️⃣ 실패 조건: a^(r/2) ≡ -1 (mod N)
    if ar2 == N - 1:
        print("a^(r/2) ≡ -1 (mod N) → 실패")
        return None
    
    # 8️⃣ gcd(a^(r/2) ± 1, N) 계산
    p = gcd(ar2 - 1, N)
    q = gcd(ar2 + 1, N)
    
    # 9️⃣ 비자명한 인수 반환
    if p in [1, N] or q in [1, N]:
        return None
    else:
        return p, q

# 예시 실행
N = 15
result = shor_factor(N)

if result:
    print(f"성공! {N} = {result[0]} × {result[1]}")
else:
    print("이번엔 실패 — 다시 시도하세요.")
