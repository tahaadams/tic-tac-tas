# Tic Tac TAS

An adversarial search algorithm written in one day.

This file requires numpy to run, please install it with your system package manager (pip, conda, etc)

## Data Structure and Utility

I use a 2D numpy array of string to represent the gamestate, where players are represented as X and O'

The function **utility** takes as input a game state (in the data structure format described), determines whether the game has terminated, and if so, what the utility is. If the game has not terminated yet, the function should return None. Otherwise, it should return 1 if ‘X’ has won, −1 if ‘O’ has won, and 0 if the game ends in a draw.

## Minimax

The minimax search function is a "dispatch" model using three functions **value**, **max_value**, and **min_value**. rather than combine them into one single function **minimax**.

In the second case, each player is assigned an index, and minimax uses the argument player to determine whose turn it is, and hence what the  successors should be and whether to compute min or max.
