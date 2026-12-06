##Python Assignment question No.1

##Part A: Iterator class
""" Write a class called RndSeq that generates the sequence of n pseudo-random numbers starting with a
seed value x0, where n and x0 are given as parameter to the constructor. If n < 0 the object generates an
infinite sequence of numbers. The class must comply with the iterator interface (__iter__) and must
support the for statement.
"""
class RndSeq:
    ##formula for generating the pseudo-random numbers
    def __init__(self, x0, n):
        self.n = n
        self.x = x0
        self.m = 2**32
        self.a = 22695477
        self.c = 1
        self.count = 0

    ##iterator interface
    def __iter__(self):
        return self

    ##to return the next pseudo-random number in the sequence
    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration
        
        #use of forumla
        self.x = (self.a * self.x + self.c) % self.m

        #updating the count by increment of 1
        self.count += 1

        return self.x

##Part B: Generator function
"""Write a Python generator called rnd_gen(x0, n) that takes a positive integer seed x0 and an int n and
produces the sequence of the first n pseudo-random numbers (if n ≥ 0) or an infinite sequence of
numbers (if n < 0).
"""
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

def main():
    ##Testing RndSeq class in part A
    print("iterator for RndSeq class:")
    print([i for i in RndSeq(2, 10)])

    ##Testing rnd_gen generator function in patrt B
    print("\nTesting generator function:")
    print([i for i in rnd_gen(2, 10)])

##Part B: main function for testing
if __name__ == "__main__":
    main()