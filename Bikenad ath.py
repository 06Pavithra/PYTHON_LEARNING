def findpath(self,maze,row,col,path):
    if row<0 or col<0 or row>=self.N or col>=self.N:
        return False
    if maze[row][col]==0:
        return False
    if row==self.N-1 and col==self.N-1:
        print(path)
        return True
    maze[row][col]=0
    if self.findpath(maze,row+1,col,path+"D"):
        return True
    if self.findpath(maze,row,col+1,path+"R"):
        return True
        