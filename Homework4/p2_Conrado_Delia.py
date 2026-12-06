##Python Assignment question No.2

##libraries/modules for assignment
from itertools import islice, filterfalse
from functools import reduce

##part a: generator function rnd_gen and gen_rndtup
""" Write a generator gen_rndtup(m) that creates an infinite sequence of tuples (a, b) where a and b are
two random integers obtained using the rnd_gen(1, -1) generator from Problem 2 and 0 ≤ a ≤ b < m
"""
#function from problem 1(rnd_gen))
def rnd_gen(x0, n):

        x = x0
        m = 2**32
        a = 22695477
        c = 1
        count = 0

        while n < 0  or count < n:
            x = (a * x + c) % m

            yield x
            count += 1

#function for gen_rndtup
def gen_rndtup(m):
    #calling function rnd_gen
    rnd = rnd_gen(1, -1)

    #loop for infinite sequence of tuples (a, b)
    while True:
        a = next(rnd) % m
        b = next(rnd) % m

        if a <= b:
            yield (a, b)

##part b: creating filter function for generator function 
"""Write code that uses lambda expressions, the itertools.islice function
(https://docs.python.org/3/library/itertools.html#itertools.islice), and the filterfalse function to display
the first 8 generated tuples (a, b) from gen_rndtup(10) (from part a) that have a + b >= 6.
Example: with n==10 the output could be: (2,5), (5,5), (1,6),(7,9),...
"""
#creating a filter function that will filer the tuples (a, b) from gen_rndtup(10) that have a + b >= 6
def f_tuples():
    #calling gen_rndtup
    rnd = gen_rndtup(10)

    #producing tuples that have a + b >= 6
    filter_tuples = filterfalse(lambda tup: tup[0] + tup[1] < 6, rnd)

    #producint only the first 8 tuples
    result = islice(filter_tuples, 8)

    #returning tuples using loop
    for r in result:
            print(r)

##part c: for loop for generating the first 8 tuples that arent a>b
""" Write a for loop using generator expressions and the zip function to display the first 8 tuples (a, b),
where a is obtained using generator rnd_gen(1, -1), b is obtained using generator rnd_gen(2, -1), and 0
≤ a ≤ b ≤ 100. The idea is to filter out tuples for which a > b.
"""
#generator and zip function with for loop
def c_f_tuples():
    #function call for both generator seeds
    rnd_a = rnd_gen(1, -1)
    rnd_b = rnd_gen(2, -1)

    #numbers between 0 and 100
    nums_1 = map(lambda i: i % 101, rnd_a)
    nums_2 = map(lambda i: i % 101, rnd_b)

    #using zip function to create tuples
    tups = zip(nums_1, nums_2)

    #filtering out tuples for which a > b
    f_tups = (tup for tup in tups if tup[0] <= tup[1])

    #getting and showing only the first 8 tuples
    results = islice(f_tups, 8)

    #loop for showing tuples
    for r in results:
        print(r)

##part d: function using lambda, map(), isilce(), and filer() to filer out numbers between 0 and 100 that are divisible by 13
"""  Write code with the gen_rnd(1, -1) generator, lambda expressions, map(), itertools.islice, and the
filter functions to display the first 10 random numbers between 0 and 100 that are divisible to 13.
"""
#function for filtering out numbers between 0 and 100 that are divisible by 13
def d_f_nums():
    #calling the generator function
    rnd_d = rnd_gen(1, -1)

    #getting numbers between 0 and 100
    nums = map(lambda i: i % 101, rnd_d)

    #filtering out numbers that are divisible by 13 
    f_nums = filter(lambda x: x % 13 == 0, nums)

    #getting only the first 10 numbers
    results = islice(f_nums, 10)

    #loop for showing numbers
    for r in results:
        print(r)

##part e: function to sum up the first 10 generated tuples that have sum a+b >=5
""" Write code with generator gen_rndtup(m=10) from part a), lambda expressions, map(), the
itertools.islice, functools.reduce(), and the filter functions to display the sum of first 10 generated
tuples (a, b) that have sum a + b >= 5
"""
#function to sum up the first 10 generated tuples that have sum a+b >=5
def e_sum_tups():
    #calling the generator function
    rnd_e = gen_rndtup(10)

    #filtering out tuples that have sum a+b >= 5
    f_tups = filter(lambda tup: tup[0] + tup[1] >= 5, rnd_e)

    #getting only the first 10 tuples
    results = islice(f_tups, 10)

    #putting results into lsit
    tups = list(results)

    #retrieving numbers from tuples
    nums_a = map(lambda tup: tup[0], tups)
    nums_b = map(lambda tup: tup[1], tups)

    #summing up the numbers from tuples
    sum_a = reduce(lambda a, b: a + b, nums_a)
    sum_b = reduce(lambda a, b: a + b, nums_b)

    #showing results as tuples
    total_sum = (sum_a, sum_b)
    print(total_sum)




def main():
    ##testing for parts a-e
    #Testing generator function in Part A
    print("A: Generator results: ")

    rnd = gen_rndtup(10)

    for i in range(10):
        print(next(rnd))

    #Testing filter function in Part B
    print("\nB: Tuples where a + b >= 6: ")

    f_tuples()

    #Testing filter function in Part C
    print("\nC: Tuples using zip:")
    c_f_tuples()

    #Testing filter function for Part D
    print("\nD: Divisible by 13:")
    d_f_nums()

    #Testing filter function forPart E
    print("\nE: Sum of first 10 tuples with sum a+b >= 5")
    e_sum_tups()


if __name__ == "__main__":
    main()


