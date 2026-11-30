"""Compare exact prime counts with x / log(x), using only the standard library."""

from math import isqrt, log


def prime_sieve(limit: int) -> bytearray:
    if limit < 0:
        raise ValueError("limit must be non-negative")

    flags = bytearray(b"\x01") * (limit + 1)
    flags[0] = 0
    if limit >= 1:
        flags[1] = 0

    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            start = prime * prime
            flags[start : limit + 1 : prime] = b"\x00" * (
                (limit - start) // prime + 1
            )
    return flags


def main() -> None:
    points = tuple(10**exponent for exponent in range(1, 8))
    flags = prime_sieve(points[-1])
    count = 0
    previous = 0

    print("| x | pi(x) | x/log(x) | pi(x)/(x/log(x)) |")
    print("| ---: | ---: | ---: | ---: |")
    for x in points:
        count += sum(flags[previous + 1 : x + 1])
        estimate = x / log(x)
        ratio = count / estimate
        print(f"| {x:,} | {count:,} | {estimate:,.2f} | {ratio:.6f} |")
        previous = x


if __name__ == "__main__":
    main()
