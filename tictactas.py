import numpy as np

print('I use a 2D numpy array of string to represent the gamestate, where players are represented as X and O')
print((np.array([['O', 'O', 'X'],
				 ['X', ' ', 'O'],
				 ['X', 'X', 'O']])))

print('\n')

def utility(state, player, turnPlayer):
	# print('utility state:', state)
	winner = ' '

	for player in ['X', 'O']:
		if (row_win(state, player) or
			col_win(state, player) or
			diag_win(state, player)):

			winner = player
	
	if np.all(state != ' ') and winner == ' ':
		winner = '-'
	
	# print('winner:', winner)

	if winner == turnPlayer:
		return 1;
	elif winner == '-':
		return 0;
	elif winner == player:
		return -1;
	else:
		return None

def row_win(state, player):
	for x in range(len(state)):
		win = True

		for y in range(len(state)):
			if state[x, y] != player:
				win = False
				continue

		if win == True:
			return(win)
	return(win)

def col_win(state, player):
	for x in range(len(state)):
		win = True

		for y in range(len(state)):
			if state[y][x] != player:
				win = False
				continue

		if win == True:
			return(win)
	return(win)

def diag_win(state, player):
	win = True
	y = ' '
	for x in range(len(state)):
		if state[x, x] != player:
			win = False
	if win:
		return win
	win = True
	if win:
		for x in range(len(state)):
			y = len(state) - 1 - x
			if state[x, y] != player:
				win = False
	return win

print('The game has not terimated yet, returns None')
print(np.array([['O', 'O', 'X'],
				['X', ' ', 'O'],
				['X', 'X', 'O']]))
print (utility(np.array([['O', 'O', 'X'],
 						 ['X', ' ', 'O'],
 						 ['X', 'X', 'O']]), 'X', 'X'))

print('X has won, returns 1')
print(np.array([['O', 'O', 'X'],
				['X', 'X', 'O'],
				['X', 'X', 'O']]))
print (utility(np.array([['O', 'O', 'X'],
 						 ['X', 'X', 'O'],
 						 ['X', 'X', 'O']]), 'X', 'X'))

print('O has won, returns -1')
print(np.array([['O', 'O', 'O'],
				['X', 'X', 'O'],
				['X', 'X', ' ']]))
print (utility(np.array([['O', 'O', 'O'],
 						 ['X', 'X', 'O'],
 						 ['X', 'X', ' ']]), 'X', 'X'))

print('The game ends in a  draw, returns 0')
print(np.array([['O', 'X', 'X'],
				['X', 'O', 'O'],
				['X', 'O', 'X']]))
print (utility(np.array([['O', 'X', 'X'],
 						 ['X', 'O', 'O'],
 						 ['X', 'O', 'X']]), 'X', 'X'))

print('\n')

print('my dispatch model of minimax returns a tuple of (int, (int, int)) where int is the utility value and (int,int) is the move')

print('\n')

def value(state, player, turnPlayer):
	utilityValue = utility(state, player, turnPlayer)
	if utilityValue is not None:
		return (utilityValue, None)
	
	successor = state.copy()

	if player == turnPlayer:
		return max_value(successor, player, turnPlayer)
	else:
		return min_value(successor, player, turnPlayer)

def max_value(state, player, turnPlayer):
	maxValue = (float('-inf'), None)

	if player == 'X':
		nextPlayer = 'O'
	elif player == 'O':
		nextPlayer = 'X'
	
	actions = legal_actions(state)
	for action in actions:
		successor = state.copy()
		successor[action] = player
		nextValue = value(successor, nextPlayer, turnPlayer)
		if len(actions) == 1:
			maxValue = (nextValue[0], action)
		if nextValue[0] > maxValue[0]:
			maxValue = (nextValue[0], action)
        
	return maxValue

def min_value(state, player, turnPlayer):
	minValue = (float('inf'), None)

	if player == 'X':
		nextPlayer = 'O'
	elif player == 'O':
		nextPlayer = 'X'
	
	actions = legal_actions(state)
	for action in actions:
		successor = state.copy()
		successor[action] = player
		nextValue = value(successor, nextPlayer, turnPlayer)
		if len(actions) == 1:
			minValue = (nextValue[0], action)
		if nextValue[0] < minValue[0]:
			minValue = (nextValue[0], action)
        
	return minValue

def legal_actions(state):
	l = []

	for i in range(len(state)):
		for j in range(len(state)):

			if state[i][j] == ' ':
				l.append((i, j))
	return(l)

s_6 = np.array([['O', 'O', 'X'],
				 ['X', ' ', 'O'],
				 [' ', ' ', 'X']])
print('s_6:\n', s_6)
print('minimax:', value(s_6, 'X', 'X'))
print('The move ', value(s_6, 'X', 'X')[1], ' was the optimal winning move in Ex2 Q6(a).')

blank = np.array([[' ', ' ', ' '],
				  [' ', ' ', ' '],
				  [' ', ' ', ' ']])
print('blank inital state:\n', blank)
print('minimax:', value(blank, 'X', 'X'))
print('The minimax value from a blank inital state is', value(blank, 'X', 'X')[0], ', indicating a draw')

print('\n')

s_1 = np.array([[' ', ' ', ' '],
				 [' ', ' ', ' '],
				 [' ', ' ', 'X']])
print('s_1:\n', s_1)
print('O minimax s_1 to s_2:', value(s_1, 'O', 'O')[1])
s_2 = np.array([['O', ' ', ' '],
				 [' ', ' ', ' '],
				 [' ', ' ', 'X']])
print('s_2:\n', s_2)
print('s_2 is an optimal move from O')
print('X minimax s_2 to s_3:', value(s_2, 'X', 'X')[1])
s_3 = np.array([['O', ' ', ' '],
				 ['X', ' ', ' '],
				 [' ', ' ', 'X']])
print('s_3:\n', s_3)
print('s_3 is a suboptimal move from X')
print('O minimax s_3 to s_4:', value(s_3, 'O', 'O')[1])
s_4 = np.array([['O', 'O', ' '],
				 ['X', ' ', ' '],
				 [' ', ' ', 'X']])
print('s_4:\n', s_4)
print('s_4 is a suboptimal move from O')
print('X minimax s_4 to s_5:', value(s_4, 'X', 'X')[1])
s_5 = np.array([['O', 'O', 'X'],
				 ['X', ' ', ' '],
				 [' ', ' ', 'X']])
print('s_5:\n', s_5)
print('s_5 is an optimal move from X')
print('O minimax s_5 to s_6:', value(s_5, 'O', 'O')[1])
s_6 = np.array([['O', 'O', 'X'],
				 ['X', ' ', 'O'],
				 [' ', ' ', 'X']])
print('s_6:\n', s_6)
print('O has no optimal moves from s_5')

print('\n')
print('Both X and O played suboptimally in s_3 and s_4 respectively.')
print('s_5 reveals that O cannot make any optimal moves, as Xs optimal win is secured as early as s_6.')
print('\n')
