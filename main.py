# working with sets
from pyscript import display # type: ignore


# volleyballclub = {'Me', 'Myself', 'I'} # specyfiying sets
# friends.add('Ako') # adding an element
# friends.remove('Me') # removing an element
# friend_checker = 'I' in friends # checking the existence of an element

# display(friends, target='output')
# display(friend_checker, target='output')

#set operators
volleyballclub = {'lambot', 'lecaroz', 'belen'}
basketballclub = {'sangreo', 'lambot', 'abbat'}
member_checker = 'abbat' in basketballclub # checking the existence of an element
only_in_bball = basketballclub.difference(volleyballclub)
only_in_vball = volleyballclub.difference(basketballclub)

display(volleyballclub ^ basketballclub, target='output') # symetric difference/exclusive
display(volleyballclub & basketballclub, target='output') # intersections
display(only_in_bball, target='output') # in first club
display(only_in_vball, target='output') # in second club
display(volleyballclub - basketballclub, target='output') # different


# display(A | B, target='output') # union
# display(A & B, target='output') # intersections
# display(A - B, target='output') # different
# display(A ^ B, target='output') # symetric difference/exclusive or
# display(A < B, target='output') # proper subset
# display(A >= B, target='output') # superset
# display(A > B, target='output') # proper subset

# c = frozenset(['Twilight', 'Harry Potter', 'Bible']) # converting into a frozenset
# books.add('A Good Girl\'s Guide to murder')

# display(books, target='output')