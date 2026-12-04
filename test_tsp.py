from itertools import permutations
import pytest
from analytics.tsp import optimize, tour_length

def test_exact_matches_brute_force():
    p=[(26,-98),(34,-118),(39,-105),(42,-88),(33,-112)]
    order,cost=optimize(p)
    assert order[0]==order[-1]==0
    assert sorted(order[:-1])==list(range(len(p)))
    assert cost==pytest.approx(min(tour_length(p,[0,*x,0]) for x in permutations(range(1,len(p)))))
    assert cost==pytest.approx(tour_length(p,order))

def test_two_nodes():
    p=[(0,0),(0,1)]; order,cost=optimize(p)
    assert order==[0,1,0] and cost==pytest.approx(tour_length(p,order))
