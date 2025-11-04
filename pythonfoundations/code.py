import numpy as np

def solve(input_grid):
    """
    Transform the input grid according to the pattern.
    
    Args:
        input_grid (List[List[int]]): 2D list of integers representing the input grid
            0: Black     1: Blue       2: Red        3: Green     4: Yellow
            5: Grey      6: Fuchsia    7: Orange     8: Teal      9: Brown
            
    Returns:
        List[List[int]]: 2D list of integers representing the transformed grid
    """
    # Get grid dimensions
    height = len(input_grid)
    width = len(input_grid[0])
    
    # Create output grid with same dimensions
    output_grid = [[0 for _ in range(width)] for _ in range(height)]
    
    # TODO: Implement your solution here
    # Study the examples to understand the pattern
    for i in range(height):
        for j in range(width):
            if input_grid[i][j] == 1:
                output_grid[i][j] = 0
            else:
                output_grid[i][j] = input_grid[i][j]
    
    return output_grid


input_grid = [
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 1, 2, 2, 1, 0, 0, 1, 5, 5, 1, 0, 0, 0, 1, 7, 7, 1, 0, 0],
  [0, 1, 2, 2, 1, 0, 0, 1, 5, 5, 1, 0, 0, 0, 1, 7, 7, 1, 0, 0],
  [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 1, 3, 3, 1, 0, 0, 1, 9, 9, 1, 0, 0, 0, 1, 6, 6, 1, 0, 0],
  [0, 1, 3, 3, 1, 0, 0, 1, 9, 9, 1, 0, 0, 0, 1, 6, 6, 1, 0, 0],
  [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 4, 4, 1, 0, 0, 0, 1, 2, 2, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 4, 4, 1, 0, 0, 0, 1, 2, 2, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

output = solve(input_grid)