from __future__ import print_function
from game import sd_peers, sd_spots, sd_domain_num, init_domains, \
    restrict_domain, SD_DIM, SD_SIZE
import random, copy

class AI:
    def __init__(self):
        pass

    def solve(self, problem):
       # initialize domains and restrict them based on the problem
       domains = init_domains()
       restrict_domain(domains, problem)
       # store cells with an assigned value
       assignments = {}
       # used to backtrack (remember previous states)
       stack = []
       # make deep copy so dont modify original
       domains = copy.deepcopy(domains)

        # run until solution or failure
       while True:
           #  repeatedly propagate constraints
           # (if a cell has only one value left, remove that value from all peers)
           # forward checking
           changed = True
           while changed:
               changed = False
               for spot in sd_spots:
                   if spot not in assignments and len(domains[spot]) == 1:
                       val = domains[spot][0]
                       assignments[spot] = [val]
                       for peer in sd_peers[spot]:
                           if val in domains[peer]:
                               domains[peer] = [v for v in domains[peer] if v != val]
                               changed = True
                               if not domains[peer]:
                                   break


           # check for solution if all cells are assigned
           if len(assignments) == len(sd_spots):
               return assignments


           # check for failure -> if any cells have no possible values left
           # check if no previous states to backtrack
           # else restore previous state from stack and continue
           failed = any(len(domains[spot]) == 0 for spot in sd_spots)
           if failed:
               if not stack:
                   return None
               # backtrack to 
               assignments, domains, spot, tried = stack.pop()
               domains = copy.deepcopy(domains)
               assignments = copy.deepcopy(assignments)
               # remove tried value from domain
               domains[spot] = [v for v in domains[spot] if v not in tried]
               continue


           # make a decision (choose cell with min vals remaining)
           unassigned = [s for s in sd_spots if s not in assignments and len(domains[s]) > 0]
           spot = min(unassigned, key=lambda s: len(domains[s]))
           tried = []
           # try each value in domain
           for val in domains[spot]:
               # save state for backtracking
               stack.append((copy.deepcopy(assignments), copy.deepcopy(domains), spot, tried + [val]))
               # assign value and break to propagate
               domains[spot] = [val]
               break
           else:
               # if no value left to try, backtrack
               if not stack:
                   return None
               assignments, domains, spot, tried = stack.pop()
               domains[spot] = [v for v in domains[spot] if v not in tried]



    # parses "problem" into a SAT problem
    # of input form to the program 'picoSAT';
    # returns a string usable as input to picoSAT
    # (do not write to file)
    def sat_encode(self, problem):
        text = ""
        return text

    # takes as input the dictionary mapping 
    # from variables to T/F assignments solved for by picoSAT;
    # returns a domain dictionary of the same form 
    # as returned by solve()
    def sat_decode(self, assignments):
        domains = {}
        for spot in sd_spots:
            domains[spot] = [1]
        return domains