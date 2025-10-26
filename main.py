import numpy
import os
import time

frame = numpy.array([[0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 1, 1, 1, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0]])

def compute_number_of_neighbors(paded_frame, index_row, index_column):
	number_of_neighbors = paded_frame[index_row - 1][index_column - 1] +\
						  paded_frame[index_row - 1][index_column] +\
						  paded_frame[index_row - 1][index_column + 1] +\
						  paded_frame[index_row][index_column - 1] +\
						  paded_frame[index_row][index_column + 1] +\
						  paded_frame[index_row + 1][index_column - 1] +\
						  paded_frame[index_row + 1][index_column] +\
						  paded_frame[index_row + 1][index_column + 1]

	return number_of_neighbors

def get_cell_next_state(cell, cell_number_of_neighbors):
	if cell:
		if cell_number_of_neighbors == 2 or cell_number_of_neighbors == 3:
			return 1
		else:
			return 0
	else:
		if cell_number_of_neighbors == 3:
			return 1
		else:
			return 0


def compute_next_frame(frame):

	paded_frame = numpy.pad(frame, 1, mode="constant")
	for row in range(1, len(paded_frame) - 1):
		next_cell = 0
		number_of_neighbors = 0
		for column in range(1, len(paded_frame[row]) - 1):
			number_of_neighbors = compute_number_of_neighbors(paded_frame, row, column)
			next_cell = get_cell_next_state(paded_frame[row][column], number_of_neighbors)
			frame[row - 1][column - 1] = next_cell
		
	return frame


while True :
	print(frame)
	time.sleep(1)
	os.system("cls")
	compute_next_frame(frame)

