import math

# %% FunSimple13: SortDec3
def SortDec3(A, B, C):
    """A, B, C sonlarini kamayish tartibiga soladi"""
    lst = [A, B, C]
    lst.sort(reverse=True)
    return lst[0], lst[1], lst[2]

# Test:
a1, b1, c1 = SortDec3(10, 45, 20)
print(f"13-masala (Saralash): {a1, b1, c1}")


# %% FunSimple14: ShiftRight3
def ShiftRight3(A, B, C):
    """O'ngga siklik siljitish: A->B, B->C, C->A"""
    return C, A, B

# Test:
print(f"14-masala (O'ngga): {ShiftRight3(1, 2, 3)}")


# %% FunSimple15: ShiftLeft3
def ShiftLeft3(A, B, C):
    """Chapga siklik siljitish: C->B, B->A, A->C"""
    return B, C, A

# Test:
print(f"15-masala (Chapga): {ShiftLeft3(1, 2, 3)}")


# %% FunSimple16: ishora
def ishora(x):
    if x < 0: return -1
    elif x > 0: return 1
    else: return 0

# Test: ishora(a) + ishora(b)
a, b = -10, 5
natija16 = ishora(a) + ishora(b)
print(f"16-masala (Ishora yig'indisi): {natija16}")


# %% FunSimple17: RootsCount
def RootsCount(A, B, C):
    """Kvadrat tenglama ildizlari soni"""
    D = B**2 - 4*A*C
    if D > 0: return 2
    elif D == 0: return 1
    else: return 0

# Test: x^2 - 5x + 6 = 0
print(f"17-masala (Ildizlar soni): {RootsCount(1, -5, 6)}")


# %% FunSimple18 & 19: CircleS va RingS
def CircleS(R):
    Pi = 3.1415
    return Pi * (R**2)

def RingS(R1, R2):
    """Ikki aylana orasidagi yuza"""
    return abs(CircleS(R1) - CircleS(R2))

# Test:
print(f"19-masala (Halqa yuzi): {RingS(10, 5)}")


# %% FunSimple20: TriangleP
def TriangleP(A, B):
    """To'g'ri burchakli uchburchak perimetri"""
    C = math.sqrt(A**2 + B**2)
    return A + B + C

# Test:
print(f"20-masala (Perimetr): {TriangleP(3, 4)}")


# %% FunSimple21: SumRange
def SumRange(A, B):
    if A > B: return 0
    return sum(range(A, B + 1))

# Test:
A, B, C = 1, 5, 8
print(f"21-masala: {SumRange(A, B) + SumRange(B, C)}")


# %% FunSimple22: Calc
def Calc(A, B, Op):
    """1-ayirish, 2-ko'paytirish, 3-bo'lish, boshqalar-qo'shish"""
    if Op == 1: return A - B
    elif Op == 2: return A * B
    elif Op == 3: return A / B if B != 0 else "Xato"
    else: return A + B

# Test:
print(f"22-masala (Kalkulyator): {Calc(10, 5, 2)}")


# %% FunSimple23: Quarter
def Quarter(X, Y):
    """Nuqta qaysi chorakda ekanligi"""
    if X > 0 and Y > 0: return 1
    elif X < 0 and Y > 0: return 2
    elif X < 0 and Y < 0: return 3
    elif X > 0 and Y < 0: return 4

# Test:
print(f"23-masala (Chorak): {Quarter(-3, 4)}")


# %% FunSimple24 & 25: Even va IsSquare
def Even(K):
    return K % 2 == 0

def IsSquare(K):
    if K < 0: return False
    return math.isqrt(K)**2 == K

# Test:
print(f"24-masala (Juftmi?): {Even(8)}")
print(f"25-masala (Kvadratmi?): {IsSquare(25)}")


# %% FunSimple26 & 27: IsPower5 va IsPowerN
def IsPower5(K):
    if K <= 0: return False
    while K % 5 == 0: K //= 5
    return K == 1

def IsPowerN(K, N):
    if K <= 0 or N <= 1: return K == 1
    while K % N == 0: K //= N
    return K == 1

# Test:
print(f"26-masala (5 ning darajasimi?): {IsPower5(125)}")
print(f"27-masala (N ning darajasimi?): {IsPowerN(81, 3)}")