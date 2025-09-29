#Codewars "Permutation Averge" Solution
#imports math and permutation libraries, then splits the given int into a list, and runs all the permutations, takes an average, rounds it, then returns it.
# https://www.codewars.com/kata/56b18992240660a97c00000a/solutions/python 


from itertools import permutations
import math
def permutation_average(n):
    n = str(n)
    digits = list(n)
    
    all_perms = set(permutations(digits))  
    numbers = [int("".join(p)) for p in all_perms]
    
    return round(sum(numbers) / len(numbers))