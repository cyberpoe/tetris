#!/usr/bin/env python3
import sys
if sys.version_info[0] < 3:
    from Tkinter import * #Tk, Label, Frame, Button, StringVar, Entry
else:
    from tkinter import * #Tk, Label, Frame, Button, StringVar, Entry
    from tkinter import *
import random
from threading import *
import time
import logging

# Log-levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
logging.basicConfig(level=logging.WARNING)

class GameState:
    IDLE = 0
    RUNNING = 1
    GAMEOVER = 2

class Block():
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        self.canvas = canvas        
        self.width = width
        self.height = height
        self.tile_width = tile_width
        self.tile_height = tile_height
        self.blocks = blocks
        # Start position of block
        self.x = int(int((self.width / 2)) % self.tile_width)-1
        self.y = 0
        self.bg_squares = bg_squares
        self.game_over = gameOver
        self.squares = []
    def init(self):
        self.initDraw()
        if self.is_ok_to_draw():
            self.draw_current()
        else:
            self.remove()
            self.game_over()
    
    def initDraw(self):
        self.squares.append(self.canvas.create_rectangle(0,0,
                                                         self.tile_width,
                                                         self.tile_height,
                                                         fill=self.color))
        self.squares.append(self.canvas.create_rectangle(0,0,
                                                         self.tile_width,
                                                         self.tile_height,
                                                         fill=self.color))
        self.squares.append(self.canvas.create_rectangle(0,0,
                                                         self.tile_width,
                                                         self.tile_height,
                                                         fill=self.color))
        self.squares.append(self.canvas.create_rectangle(0,0,
                                                         self.tile_width,
                                                         self.tile_height,
                                                         fill=self.color))
    def speed_down(self):
        if self.down_ok():
            pass
        else:
            pass
    def down_ok(self):
        self.y += 1
        if self.is_ok_to_draw():
            self.delta_x = 0
            self.delta_y = 1
            self.move()
            return True
        else:
            self.y -= 1
            return False
    def left(self):
        self.x -= 1
        if self.is_ok_to_draw():
            self.delta_x = -1
            self.delta_y = 0
            self.move()
        else:
            self.x += 1
    def right(self):
        self.x += 1
        if self.is_ok_to_draw():
            self.delta_x = 1
            self.delta_y = 0
            self.move()
        else:
            self.x -= 1
    def flip(self):
        old_bm = self.bm_current
        self.bm_current += 1
        if self.bm_current >= len(self.bitmaps):
            self.bm_current = 0
        if self.is_ok_to_draw():
            self.draw_current()
        else:
            self.bm_current = old_bm
    def keypress(self, event):
        if event.char == "A" or event.char == "a" or event.keysym == "Left":
            self.left()
        elif event.char == "D" or event.char == "d" or event.keysym == "Right":
            self.right()
        elif event.char == "W" or event.char == "w" or event.keysym == "Up":
            self.flip()
        elif event.char == "S" or event.char == "s" or event.keysym == "Down":
            self.speed_down()
        else:
            logging.warning("unknown key", event.char, event.keysym)
    def move(self):
        self.draw_current()
    def remove(self):
        for square in self.squares:
            self.canvas.delete(square)
    def is_ok_to_draw(self):
        for y in range(4):
            for x in range(4):
                if self.bitmaps[self.bm_current][y][x] == 1:
                    xx = self.x + x
                    yy = self.y + y
                    if xx < 0 or xx > self.width-1:
                        return False
                    if yy > self.height - 1:
                        return False
                    if self.blocks[yy][xx] != 0:
                        return False
        return True
    def paste_blocks(self):
        for y in range(4):
            for x in range(4):
                if self.bitmaps[self.bm_current][y][x] == 1:
                    xx = self.x + x
                    yy = self.y + y
                    self.canvas.itemconfig(self.bg_squares[yy][xx], fill=self.color)
                    self.blocks[yy][xx] = 1
    def draw_current(self):
        i = 0
        for y in range(4):
            for x in range(4):
                if self.bitmaps[self.bm_current][y][x] == 1:
                    square = self.squares[i]
                    self.canvas.moveto(square,
                                        (self.x+x)*self.tile_width+1, #Adjust position
                                        (self.y+y)*self.tile_height+1)# ==== || ====
                    i += 1

class SQBlock(Block):
    bitmaps = [[[0, 1, 1, 0],
                [0, 1, 1, 0],
                [0, 0, 0, 0],
                [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "blue"
        self.init()

class IBlock(Block):
    bitmaps = [[[0, 1, 0, 0],
                [0, 1, 0, 0],
                [0, 1, 0, 0],
                [0, 1, 0, 0]],
               [[0, 0, 0, 0],
                [1, 1, 1, 1],
                [0, 0, 0, 0],
                [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)

        self.color = "red"
        self.init()

class SBlock(Block):
    bitmaps =  [[[1, 0, 0, 0],
                 [1, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 1, 1, 0],
                 [1, 1, 0, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "yellow"
        self.init()

class ZBlock(Block):
    bitmaps =  [[[0, 1, 0, 0],
                 [1, 1, 0, 0],
                 [1, 0, 0, 0],
                 [0, 0, 0, 0]],
                [[1, 1, 0, 0],
                 [0, 1, 1, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "purple"
        self.init()

class TBlock(Block):
    bitmaps =  [[[1, 1, 1, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 1, 0, 0],
                 [1, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 1, 0, 0],
                 [1, 1, 1, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 1, 0, 0],
                 [0, 1, 1, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "magenta"
        self.init()

class LBlock(Block):
    bitmaps =  [[[0, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 1, 1, 0],
                 [0, 0, 0, 0]],
                [[0, 0, 0, 0],
                 [1, 1, 1, 0],
                 [1, 0, 0, 0],
                 [0, 0, 0, 0]],
                [[1, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 0, 1, 0],
                 [1, 1, 1, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "orange"
        self.init()

class ILBlock(Block):
    bitmaps =  [[[0, 1, 0, 0],
                 [0, 1, 0, 0],
                 [1, 1, 0, 0],
                 [0, 0, 0, 0]],
                [[1, 0, 0, 0],
                 [1, 1, 1, 0],
                 [0, 0, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 1, 1, 0],
                 [0, 1, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 0]],
                [[0, 0, 0, 0],
                 [1, 1, 1, 0],
                 [0, 0, 1, 0],
                 [0, 0, 0, 0]]]
    bm_current = 0
    def __init__(self, canvas, width, height, tile_width, tile_height, 
                 blocks, bg_squares, gameOver):
        super().__init__(canvas, width, height, tile_width, tile_height, 
                         blocks, bg_squares, gameOver)
        self.color = "cyan"
        self.init()

class Board:
    colors = ["blue", "green", "black", "red", "purple", "pink", "orange"]
    SQ = 0
    I = 1
    S = 2
    Z = 3
    T = 4
    L = 5
    IL = 6
    blockTypes = [SQ, I, S, Z, T, L, IL]
    gameState = GameState.IDLE
    def __init__(self):
        self.boardWidth = 280
        self.boardHeight = 504
        self.nrOfTilesX = 10
        self.nrOfTilesY = 18
        self.tileWidth =  int(self.boardWidth/self.nrOfTilesX)
        self.tileHeight = int(self.boardHeight/self.nrOfTilesY)
        self.prevWidth = self.tileWidth*4
        self.prevHeight = self.tileHeight*4
        self.bg_squares = []
        self.block = None
        self.gameOverText = None
        self.gamePausedText = None
        self.canvas = None

        self.nextBlock = None
        self.score = 0
        self.counter = 0
        self.gamePaused = False
        self.removingRows = False
        #self.delay = 0.7
        self.blocks = []


#################################################################
# MAIN class ####################################################
#################################################################
class Gui(Tk):
    def __init__(self, *args, **kwargs):
        Tk.__init__(self, *args, **kwargs)
        #self.master.geometry("800x600+10+10")
        self.wm_title("Tetris \u00a9 2022-2024 Cyberpoe")

        self.board = Board()

        self.score_label = None
        self.counter_label = None

        self.protocol("WM_DELETE_WINDOW", self.onClosing)
        self.init()

        self.createWidgets()

    def init(self):
        self.bind("<Return>",  self.startPause)
        random.seed(time.time())
        if self.board.block:
            self.board.block.remove()
        if self.board.gameOverText:
            if self.canvas:
                self.canvas.itemconfigure(self.board.gameOverText, text="")
                self.canvas.delete(self.board.gameOverText)
                self.board.gameOverText = None

        self.board.nextBlock = None
        self.board.score = 0
        self.board.counter = 0
        self.board.gamePaused = False
        self.board.removingRows = False
        #self.board.delay = 0.7
        self.board.blocks = []
        for y in range(self.board.nrOfTilesY):
            row = []
            for x in range(self.board.nrOfTilesX):
                row.append(0)
            self.board.blocks.append(row)

        self.updateScore()
        self.updateCounter()

    def createWidgets(self):
        self.frame = Frame(self)
        self.frame.grid(column=0, row=0)

        self.createMainFrames()
        self.createPanel()
        self.createBoard()
        self.createPreviewBoard()

    def test(self):
        pass
    def onClosing(self):
        self.destroy()
        sys.exit()

    def createMainFrames(self):    
        self.panel_frame = Frame(self.frame, width=240, height=300)#, bg="red")
        self.panel_frame.grid(column=0, row=0, sticky=N)

        self.board_frame = Frame(self.frame, width=350, height=350)#, bg="blue")
        self.board_frame.grid(column=1, row=0)

    def createPanel(self):
        self.game_frame = Frame(self.panel_frame, borderwidth=3, relief=GROOVE)
        self.game_frame.grid(column=0, row=0, sticky=N)

        self.score_label = Label(self.game_frame, borderwidth=3, relief=SUNKEN, font=("Arial", 12))
        self.score_label.grid(column=0, row=0, columnspan=2, sticky=W+E)

        self.counter_label = Label(self.game_frame, borderwidth=3, relief=SUNKEN, font=("Arial", 12))
        self.counter_label.grid(column=0, row=1, columnspan=2, sticky=W+E)
        self.counter_label.config(text = "Counter: %8d"%(self.board.counter))        
        
        self.pauseBtn = Button(self.game_frame, text="Pause", command=self.pause, font=("Arial", 12), state=DISABLED)
        self.pauseBtn.grid(column=0, row=2, sticky=W)

        self.startBtn = Button(self.game_frame, text="Start", command=self.startGame, font=("Arial", 12))
        self.startBtn.grid(column=1, row=2, sticky=E)

        self.next_label = Label(self.game_frame, borderwidth=3, relief=GROOVE, font=("Arial", 12))
        self.next_label.grid(column=0, row=3, columnspan=2, sticky=W+E)
        self.next_label.config(text = "Next")
        
    def createBoard(self):
        self.canvas = Canvas(self.board_frame, 
                             width=self.board.boardWidth+1, height=self.board.boardHeight+1,
                             bg="black")
        self.canvas.grid(column=0, row=0)

        # Game area
        for y in range(self.board.nrOfTilesY):
            square_rows = []
            for x in range(self.board.nrOfTilesX):
                square_rows.append(self.canvas.create_rectangle(x*self.board.tileWidth+2,y*self.board.tileHeight+2,
                                                                x*self.board.tileWidth+self.board.tileWidth+2,y*self.board.tileHeight+self.board.tileHeight+2, 
                                                                fill="darkgreen"))
            self.board.bg_squares.append(square_rows)
        self.updateScore()

    def createPreviewBoard(self):
        self.canvPrev = Canvas(self.panel_frame,
                               width=self.board.prevWidth+1, height=self.board.prevHeight+1,
                               bg="black", relief=SUNKEN)
        self.canvPrev.grid(column=0, row=4)

        # Next block area
        for y in range(4):
            for x in range(4):
                self.canvPrev.create_rectangle(x*self.board.tileWidth+2, y*self.board.tileHeight+2,
                                               x*self.board.tileWidth+self.board.tileWidth+2,y*self.board.tileHeight+self.board.tileHeight+2, 
                                               fill="darkgreen")
    def startGame(self):
        logging.info("Start game!")
        self.board.gameState = GameState.RUNNING

        for y in range(self.board.nrOfTilesY):
            for x in range(self.board.nrOfTilesX):
                self.canvas.itemconfig(self.board.bg_squares[y][x], fill="darkgreen")

        self.init()
        self.loadNewBlock(random.randint(0, len(self.board.blockTypes)-1))
        self.pauseBtn.config(state = "normal")
        self.startBtn.config(state = "disabled")

        logging.info("self.board.gameState {}, self.board.gamePaused {}, self.board.removingRows {}".format(self.board.gameState, self.board.gamePaused, self.board.removingRows))

        self.after(100, self.updateGame)

    def updateScore(self):
        if self.score_label:
            self.score_label.config(text = "Score: %08d"%(self.board.score))    
        logging.debug("Update score: %lu"%self.board.score)    

    def updateCounter(self):
        if self.counter_label:
            self.counter_label.config(text = "Counter: %8d"%(self.board.counter))        

    def getNextBlock(self):
        logging.info("Get Next Block!")
        if self.board.nextBlock != None:
            self.board.nextBlock.remove()
        self.nextType = random.randint(0, len(self.board.blockTypes)-1)
        self.board.nextBlock = self.getBlock(self.nextType, self.canvPrev)
        self.board.nextBlock.x = 0
        self.board.nextBlock.y = 0
        self.board.nextBlock.move()
    def startPause(self, event):
        if event.keysym == "Return":
            self.pause()
    def loadNewBlock(self, blockType):
        self.block = self.getBlock(blockType, self.canvas)
        self.bind("<Left>",  self.block.keypress)
        self.bind("<Right>", self.block.keypress)
        self.bind("<Up>",    self.block.keypress)
        self.bind("<Down>",  self.block.keypress)
        self.bind("a", self.block.keypress)
        self.bind("d", self.block.keypress)
        self.bind("w", self.block.keypress)
        self.bind("s", self.block.keypress)
        self.bind("A", self.block.keypress)
        self.bind("D", self.block.keypress)
        self.bind("W", self.block.keypress)
        self.bind("S", self.block.keypress)
        self.getNextBlock()
        
    def getBlock(self, blockType, canvas):
        if blockType == self.board.SQ:
            return SQBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                             self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                             self.board.bg_squares, self.gameOver)
        elif blockType == self.board.I:
            return IBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                              self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                              self.board.bg_squares, self.gameOver)
        elif blockType == self.board.S:
            return SBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                              self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                              self.board.bg_squares, self.gameOver)
        elif blockType == self.board.Z:
            return ZBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                              self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                              self.board.bg_squares, self.gameOver)
        elif blockType == self.board.T:
            return TBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                              self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                              self.board.bg_squares, self.gameOver)
        elif blockType == self.board.L:
            return LBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                               self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                              self.board.bg_squares, self.gameOver)
        elif blockType == self.board.IL:
            return ILBlock(canvas, self.board.nrOfTilesX, self.board.nrOfTilesY,
                                self.board.tileWidth, self.board.tileHeight, self.board.blocks,
                               self.board.bg_squares, self.gameOver)
        else:
            pass

    def printBlocks(self):
        for y in range(14,self.board.nrOfTilesY):
            for x in range(self.board.nrOfTilesX):
                logging.debug(self.board.blocks[y][x], end="")
            logging.debug("")
    def play(self):
        pass
    def pause(self):
        if self.board.gamePaused == True:
            self.board.gamePaused = False
            self.canvas.itemconfigure(self.board.gamePausedText, text="")
            self.canvas.delete(self.board.gamePausedText)
            self.board.gamePausedText = None
        else:
            self.board.gamePaused = True
            if not self.board.gamePausedText:
                self.board.gamePausedText = self.canvas.create_text(self.board.boardWidth/2, self.board.boardHeight/2, text="Paused", fill="white", font=('Helvetica 40 bold'))
    def gameOver(self):
        logging.info("Game Over!")
        self.board.gameState = GameState.GAMEOVER
        if not self.board.gameOverText:
            self.board.gameOverText = self.canvas.create_text(self.board.boardWidth/2, self.board.boardHeight/2, text="Game Over!", fill="white", font=('Helvetica 30 bold'))
        self.pauseBtn.config(state = "disabled")
        self.startBtn.config(state = "normal")

    def flashRow(self, rowsToRemove):
        # Add effect when row is deleted
        for rrow in rowsToRemove:
            colors = []
            for x in range(self.board.nrOfTilesX):
                colors.append(self.canvas.itemcget(self.board.bg_squares[rrow][x], "fill"))
            for x in range(self.board.nrOfTilesX):
                self.canvas.itemconfig(self.board.bg_squares[rrow][x], fill="white")
            time.sleep(0.1)
            for x in range(self.board.nrOfTilesX):
                self.canvas.itemconfig(self.board.bg_squares[rrow][x], fill=colors[x])
            time.sleep(0.1)
            for x in range(self.board.nrOfTilesX):
                self.canvas.itemconfig(self.board.bg_squares[rrow][x], fill="white")
            time.sleep(0.1)
            for x in range(self.board.nrOfTilesX):
                self.canvas.itemconfig(self.board.bg_squares[rrow][x], fill=colors[x])

            for row in range(rrow,0,-1):
                for x in range(self.board.nrOfTilesX):
                    self.board.blocks[row][x] = self.board.blocks[row-1][x]
                    color = self.canvas.itemcget(self.board.bg_squares[row-1][x], "fill")
                    self.canvas.itemconfig(self.board.bg_squares[row][x], fill=color)
        rowsToRemove = []
        self.board.removingRows = False

    def checkAndRemoveFullRows(self):
        logging.info("Check and remove full rows!")
        rowsToRemove = []
        self.board.removingRows = True
        # Check if row is full
        for y in range(self.board.nrOfTilesY):
            if not 0 in self.board.blocks[y]:
                rowsToRemove.append(y)

        if len(rowsToRemove) == 0: self.board.score += 10
        if len(rowsToRemove) == 1: self.board.score += 80
        if len(rowsToRemove) == 2: self.board.score += 220
        if len(rowsToRemove) == 3: self.board.score += 500
        if len(rowsToRemove) == 4: self.board.score += 750

        Thread(target=self.flashRow, args=(rowsToRemove,)).start()

        self.updateScore()
        self.loadNewBlock(self.nextType)
    def updateGame(self):
        if self.board.gameState == GameState.RUNNING:
            if not self.board.gamePaused and not self.board.removingRows:
                self.board.counter += 1
                if self.board.counter % 20 == 0:
                    if not self.block.down_ok():
                        self.block.paste_blocks()

#                        for row in self.board.bg_squares:
#                            for i in row:
#                                print(i, self.canvas.itemcget(i, "fill"), ", ", end="")
#                            print()

                        self.updateCounter()
                    # if self.counter % 5 == 0:
                    #     self.delay -= 0.03 
                    #     logging.debug("self.counter = %d, decrease delay, new delay %d"%(self.counter, self.delay))
                    #
                        self.block.remove()
                        self.checkAndRemoveFullRows()
                    else:
                        self.updateCounter()
                #self.updateCounter()
                #time.sleep(self.delay)
                time.sleep(0.02)
            self.after(1, self.updateGame)
        else:
            pass

gui = Gui()
gui.mainloop()

