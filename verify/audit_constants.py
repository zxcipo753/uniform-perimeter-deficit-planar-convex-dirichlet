from fractions import Fraction


def ibp_bound(factor, zeroth, first, second):
    return (factor**2 * second + 3 * factor**3 * first
            + (factor**3 + 3 * factor**4) * zeroth)


def audit():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")

    pi_lo = Fraction(3)
    pi_hi = Fraction(22, 7)
    sqrt_two_lo = Fraction(7, 5)
    sqrt_two_hi = Fraction(3, 2)
    diameter = Fraction(10**20)
    width = Fraction(10**7)
    length = Fraction(10**5)
    angle = Fraction(1, 10**12)

    assert sqrt_two_lo**2 < 2 < sqrt_two_hi**2
    assert pi_hi < 4 < 2 * pi_lo
    assert 1 - pi_hi**2 / 16 > Fraction(1, 4)

    assert Fraction(32 * 3, 12 * 8) == 1
    assert Fraction(32 * 6**2, 24) == 48 < 7**2
    assert Fraction(32 * 72**2, 24) == 6912 < 84**2
    assert ibp_bound(2, 1, 7, 84) <= 600
    assert ibp_bound(4, 1, 7, 84) <= 4000
    assert ibp_bound(2, 1, 2 * 7, 2 * 84 + 2 * 7**2) <= 1600
    assert 4000**2 * 4 <= 3 * 5000**2
    assert 5000**2 * 1000**2 < length**3
    assert 4 * sqrt_two_hi <= 6
    assert Fraction(1, 12) - pi_hi * length / (angle * 2 * diameter) >= Fraction(1, 13)
    assert diameter / 12 - length >= diameter / 16
    assert width / 48 > 2 * length
    assert Fraction(1, 2) - angle > Fraction(1, 4)
    movement = sqrt_two_lo - Fraction(4, 1000) - 3600 * pi_hi / length - 4 * angle * length**2
    assert movement > Fraction(6, 5)
    assert 2 * (40 + 1600 // 40) == 160
    assert 36 / (25 * 160 * 13 * 4 * pi_hi) > Fraction(1, 20000)

    assert pi_lo / 32 >= Fraction(1, 16)
    assert 3 < (2 - Fraction(1, 4))**2
    assert 64 + 4 / pi_lo <= 66
    assert Fraction(1, 32) - Fraction(1, 128) - Fraction(66, 10**4) >= Fraction(1, 64)
    assert 10**4 * width**2 <= diameter
    assert 64 * pi_hi**2 < 20000
    assert pi_lo / 6 > Fraction(1, 4)
    assert 1 + pi_hi <= 5
    assert 3 / (1024 * pi_hi**2) > Fraction(1, 4096)

    assert Fraction(8, 27) < Fraction(3, 5)**2
    assert Fraction(1, 5) - 4 / (25 * pi_lo) > Fraction(1, 8)
    thin = Fraction(2, 5)
    margin = Fraction(9, 10)
    window = Fraction(1, 4)
    turning = -Fraction(3, 5)
    cutoff = -Fraction(1, 24)
    assert thin + Fraction(1, 2) <= margin <= 1 + cutoff
    assert thin + margin - 1 > window
    assert window - turning <= margin
    assert turning < cutoff
    assert -4 * cutoff - window < cutoff
    assert 2 * window + turning <= cutoff
    assert window + turning - cutoff <= cutoff
    assert 1 + cutoff == Fraction(23, 24)


if __name__ == "__main__":
    audit()
    print("PASS: rational constant and exponent checks (not a proof checker)")
