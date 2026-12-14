# 64-Maze Blitz solver

Fast Python solver for the make.fun 64-Maze Blitz bounty: reads a batch of
grid mazes from /input/<id>.in and writes shortest-path lengths (or -1) to
/output/<id>.out. Level-by-level BFS on a sentinel-bordered flattened grid.
