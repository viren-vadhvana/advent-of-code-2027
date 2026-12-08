import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

data = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))

def parse_details(data):
    # return data for seed, password start and password length
    details = []
    for i in data:
        key, value = i.split(":")
        details.append(value.strip(" "))

    return str(details[0]), int(details[1]), int(details[2])


def solution1(data):
    """
    use the seed to compute the string containing the password. 
    Splice the string to return the pw
    """
    seed, start, length = parse_details(data)
    text = seed
    counter = 1
    while len(text) <= start+length+1:
        s = text[counter-1:counter+counter-1]
        s = s[::-1]
        text+=s
        counter+=1
    
    return text[start-1:start+length-1]

def solution2(data):
    """
    formulaically calculate the string at the start index and recreate the password

    # each step n adds n chars. triangular growth N(N+1)/2
    # seed length is base
    # a single char at an index can be determined without building the string
    # then just join them together
    """
    seed, start, length = parse_details(data)
    start += 100000000000000


    seed_len = len(seed)
    chars = []

    for pos in range(start, start + length):
        curr = pos
        while curr > seed_len:
            n = math.isqrt(2 * (curr - seed_len))
            while seed_len + n * (n + 1) // 2 < curr:
                n += 1
            while n > 0 and seed_len + (n - 1) * n // 2 >= curr:
                n -= 1

            prev_len = seed_len + (n - 1) * n // 2
            curr = prev_len + 2 * n - curr

        chars.append(seed[curr - 1])

    return "".join(chars)



if __name__ == "__main__":
    print(solution1(data))
    print(solution2(data))
