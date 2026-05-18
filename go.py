< !DOCTYPE
html >
< html
lang = "zh-CN" >
< head >
< meta
charset = "UTF-8" >
< meta
name = "viewport"
content = "width=device-width, initial-scale=1.0" >
< title > 围棋人机对战 < / title >
< style >
body
{font - family: 'Microsoft YaHei', sans - serif;
background:  # 2c3e50; color: white; text-align: center; padding: 20px; }
h1
{margin - bottom: 20px;}
.game - info
{display: flex;
justify - content: center;
gap: 30
px;
margin - bottom: 20
px;}
.board - container
{display: inline - block;
background: linear - gradient(145
deg,  # deb887, #d2b48c); padding: 20px; border-radius: 8px; }
.board
{position: relative;
width: 570
px;
height: 570
px;}
.lines - h,.lines - v
{position: absolute;
top: 25
px;
left: 25
px;}
.lines - h
div
{height: 1px;
background:  # 5c4033; margin-bottom: 26px; }
.lines - v
div
{width: 1px;
background:  # 5c4033; position: absolute; top: 0; }
.star - point
{position: absolute;
width: 8
px;
height: 8
px;
background:  # 5c4033; border-radius: 50%; transform: translate(-50%, -50%); }
.intersection
{position: absolute;
width: 30
px;
height: 30
px;
display: flex;
justify - content: center;
align - items: center;
cursor: pointer;
z - index: 10;}
.piece
{width: 26px;
height: 26
px;
border - radius: 50 %;
z - index: 20;
position: relative;}
.piece.black
{background: radial - gradient(circle at 30 % 30 %,  # 666, #000); box-shadow: 2px 2px 4px rgba(0,0,0,0.5); }
.piece.white
{background: radial - gradient(circle at 30 % 30 %,  # fff, #ddd); box-shadow: 2px 2px 4px rgba(0,0,0,0.3); }
.controls
{margin - top: 20px;
display: flex;
justify - content: center;
gap: 10
px;}
button
{padding: 10px 20px;
font - size: 1
rem;
border: none;
border - radius: 5
px;
cursor: pointer;}
# restart-btn { background: #4CAF50; color: white; }
# pass-btn { background: #2196F3; color: white; }
# undo-btn { background: #ff9800; color: white; }
.status
{margin - top: 15px;
font - size: 1.1
rem;
min - height: 25
px;}
< / style >
    < / head >
        < body >
        < h1 > 围棋人机对战 < / h1 >
                                < div


class ="game-info" >

< div > 当前: < span
id = "current-player" > 黑方 < / span > < / div >
< div > 黑提子: < span
id = "black-captures" > 0 < / span > < / div >
< div > 白提子: < span
id = "white-captures" > 0 < / span > < / div >
< / div >
< div


class ="board-container" >

< div


class ="board" id="board" > < / div >

< / div >
< div


class ="controls" >

< button
id = "restart-btn" > 重新开始 < / button >
< button
id = "pass-btn" > 停一手 < / button >
< button
id = "undo-btn" > 悔棋 < / button >
< / div >
< div


class ="status" id="status" > < / div >

< script >
function
GoGame()
{
    this.BOARD_SIZE = 19;
this.CELL_SIZE = 27;
this.OFFSET = 25;
this.board = Array(this.BOARD_SIZE).fill(null).map(() = > Array(this.BOARD_SIZE).fill(null));
this.currentPlayer = 'black';
this.captures = {black: 0, white: 0};
this.history = [];
this.gameOver = false;
this.aiThinking = false;
this.lastMove = null;

this.starPoints = [[3, 3], [3, 9], [3, 15], [9, 3], [9, 9], [9, 15], [15, 3], [15, 9], [15, 15]];

this.renderBoard();
this.bindEvents();
}

GoGame.prototype.renderBoard = function()
{
    const
board = document.getElementById('board');
board.innerHTML = '';

const
hLines = document.createElement('div');
hLines.className = 'lines-h';
for (let i = 0; i < this.BOARD_SIZE; i++)
{
    const
line = document.createElement('div');
line.style.width = (this.BOARD_SIZE * this.CELL_SIZE) + 'px';
hLines.appendChild(line);
}
board.appendChild(hLines);

const
vLines = document.createElement('div');
vLines.className = 'lines-v';
for (let i = 0; i < this.BOARD_SIZE; i++)
{
    const
line = document.createElement('div');
line.style.height = (this.BOARD_SIZE * this.CELL_SIZE) + 'px';
line.style.left = (i * this.CELL_SIZE) + 'px';
vLines.appendChild(line);
}
board.appendChild(vLines);

for (const[row, col] of this.starPoints)
{
    const
star = document.createElement('div');
star.className = 'star-point';
star.style.left = (this.OFFSET + col * this.CELL_SIZE) + 'px';
star.style.top = (this.OFFSET + row * this.CELL_SIZE) + 'px';
board.appendChild(star);
}

for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
const intersection = document.createElement('div');
intersection.className = 'intersection';
intersection.style.left = (this.OFFSET + col * this.CELL_SIZE - 15) + 'px';
intersection.style.top = (this.OFFSET + row * this.CELL_SIZE - 15) + 'px';
intersection.dataset.row = row;
intersection.dataset.col = col;

if (this.board[row][col]) {
const piece = document.createElement('div');
piece.className = 'piece ' + this.board[row][col];
intersection.appendChild(piece);
}

board.appendChild(intersection);
}
}

document.getElementById('current-player').textContent = this.currentPlayer == = 'black' ? '黑方': '白方';
document.getElementById('black-captures').textContent = this.captures.black;
document.getElementById('white-captures').textContent = this.captures.white;
};

GoGame.prototype.bindEvents = function()
{
    const
self = this;
document.getElementById('board').addEventListener('click', function(e)
{
if (self.gameOver | | self.aiThinking)
return;

const
intersection = e.target.closest('.intersection');
if (!intersection) return;

const
row = parseInt(intersection.dataset.row);
const
col = parseInt(intersection.dataset.col);

self.makeMove(row, col);
});

document.getElementById('restart-btn').addEventListener('click', function()
{self.restart();});
document.getElementById('pass-btn').addEventListener('click', function()
{self.
pass
();});
document.getElementById('undo-btn').addEventListener('click', function()
{self.undo();});
};

GoGame.prototype.makeMove = function(row, col, isAI)
{
if (this.board[row][col])
return false;
if (!this.isValidMove(row, col)) return false;

this.history.push({
    row, col,
    player: this.currentPlayer,
prevBoard: this.board.map(function(r)
{
return [...r];}),
prevCaptures: {...
this.captures}
});

this.board[row][col] = this.currentPlayer;
this.lastMove = {row, col};
const
captured = this.removeCaptured(row, col);
this.captures[this.currentPlayer] += captured;

this.currentPlayer = this.currentPlayer == = 'black' ? 'white': 'black';

if (!isAI & & this.currentPlayer == = 'white')
{
    this.aiThinking = true;
const
self = this;
setTimeout(function()
{
    self.aiMove();
}, 500);
}

this.renderBoard();
return true;
};

GoGame.prototype.isValidMove = function(row, col, player)
{
const
currentPlayer = player | | this.currentPlayer;

if (this.board[row][col]) return false;

const
testBoard = this.board.map(function(r)
{
return [...r];});
testBoard[row][col] = currentPlayer;

const
opponent = currentPlayer == = 'black' ? 'white': 'black';
this.removeCapturedFromBoard(testBoard, row, col, opponent);

return this.hasLiberties(testBoard, row, col);
};

GoGame.prototype.hasLiberties = function(board, row, col)
{
const
visited = new
Set();
const
group = this.getGroup(board, row, col, visited);

for (const[r, c] of group) {
    const neighbors =[[r-1, c], [r+1, c], [r, c-1], [r, c+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!board[nr][nc])
return true;
}
}
}
return false;
};

GoGame.prototype.getGroup = function(board, row, col, visited)
{
const
group = [];
const
color = board[row][col];
if (!color) return group;

const
stack = [[row, col]];
while (stack.length > 0) {
const[r, c] = stack.pop();
const key = r + ',' + c;
if (visited.has(key))
continue;
if (board[r][c] !== color) continue;

visited.add(key);
group.push([r, c]);

const
neighbors = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!visited.has(nr + ',' + nc) & & board[nr][nc] == = color) {
stack.push([nr, nc]);
}
}
}
}
return group;
};

GoGame.prototype.removeCaptured = function(row, col)
{
const
opponent = this.currentPlayer == = 'black' ? 'white': 'black';
let
captured = 0;
const
visited = new
Set();

const
neighbors = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!visited.has(nr + ',' + nc) & & this.board[nr][nc] == = opponent) {
const group = this.getGroup(this.board, nr, nc, visited);
if (!this.groupHasLiberties(group)) {
for (const[r, c] of group) {
this.board[r][c] = null;
captured++;
}
}
}
}
}
return captured;
};

GoGame.prototype.removeCapturedFromBoard = function(board, row, col, opponent)
{
const
visited = new
Set();
const
neighbors = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]];

for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!visited.has(nr + ',' + nc) & & board[nr][nc] == = opponent) {
const group = this.getGroup(board, nr, nc, visited);
if (!this.groupHasLibertiesOnBoard(board, group)) {
for (const[r, c] of group) {
board[r][c] = null;
}
}
}
}
}
};

GoGame.prototype.groupHasLiberties = function(group)
{
for (const[row, col] of group) {
    const neighbors =[[row-1, col], [row+1, col], [row, col-1], [row, col+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!this.board[nr][nc])
return true;
}
}
}
return false;
};

GoGame.prototype.groupHasLibertiesOnBoard = function(board, group)
{
for (const[row, col] of group) {
    const neighbors =[[row-1, col], [row+1, col], [row, col-1], [row, col+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!board[nr][nc])
return true;
}
}
}
return false;
};

GoGame.prototype.
pass = function()
{
if (this.gameOver | | this.aiThinking) return;

this.history.push({
pass: true, player: this.currentPlayer});
this.lastMove = null;

this.currentPlayer = this.currentPlayer == = 'black' ? 'white': 'black';

if (this.currentPlayer === 'white') {
this.aiThinking = true;
const self = this;
setTimeout(function() {
self.aiMove();
}, 500);
} else {
this.renderBoard();
}
};

GoGame.prototype.aiMove = function()
{
const
moves = this.getValidMoves('white');

if (moves.length === 0) {
this.pass();
return;
}

const
center = Math.floor(this.BOARD_SIZE / 2);
const
scoredMoves = [];

for (const move of moves)
{
let
score = 0;

const
testBoard = this.board.map(function(r)
{
return [...r];});
testBoard[move.row][move.col] = 'white';

let
captured = this.applyMoveToBoard(testBoard, move.row, move.col, 'white');

if (captured > 0)
{
    score += captured * 200;
}

const
dist = Math.abs(move.row - center) + Math.abs(move.col - center);
score += (30 - dist) * 2;

const
neighbors = [[move.row - 1, move.col], [move.row + 1, move.col],
             [move.row, move.col - 1], [move.row, move.col + 1]];
let
whiteCount = 0;
let
blackCount = 0;
for (const[nr, nc] of neighbors)
{
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE)
{
if (this.board[nr][nc] === 'white') whiteCount++;
if (this.board[nr][nc] === 'black') blackCount++;
}
}
score += whiteCount * 10;
score -= blackCount * 6;

const
liberties = this.countGroupLiberties(testBoard, move.row, move.col);
score += liberties * 12;

const
atariMoves = this.findAtari(testBoard, 'black');
for (const atari of atariMoves)
{
if (atari.row === move.row & & atari.col == = move.col)
{
score += 100;
}
}

const
selfAtari = this.findAtari(testBoard, 'white');
for (const atari of selfAtari)
{
if (atari.row === move.row & & atari.col == = move.col)
{
score -= 50;
}
}

const
secondOrder = this.getSecondOrderLiberties(testBoard, move.row, move.col);
score += secondOrder.length * 6;

if (this.isEyeLike(testBoard, move.row, move.col, 'white'))
{
    score += 40;
}

if (this.isBadMove(testBoard, move.row, move.col, 'white')) {
score -= 100;
}

const influence = this.calculateInfluence(testBoard, move.row, move.col, 'white');
score += influence * 3;

const patternBonus = this.evaluateLocalPattern(this.board, move.row, move.col, 'white');
score += patternBonus;

scoredMoves.push({move, score});
}

scoredMoves.sort(function(a, b) {
return b.score - a.score;});

const
topMoves = scoredMoves.slice(0, Math.min(10, scoredMoves.length));
let
bestMove = topMoves[0].move;
let
bestScore = -Infinity;

for (const item of topMoves)
{
    const
testBoard = this.board.map(function(r)
{
return [...r];});
testBoard[item.move.row][item.move.col] = 'white';
this.applyMoveToBoard(testBoard, item.move.row, item.move.col, 'white');

let
score = this.evaluateBoard(testBoard);

const
responseMoves = this.getValidMovesFromBoard(testBoard, 'black');
if (responseMoves.length > 0)
{
    let
minResponseScore = Infinity;
for (const resp of responseMoves.slice(0, 8)) {
const
respBoard = testBoard.map(function(r)
{
return [...r];});
respBoard[resp.row][resp.col] = 'black';
this.applyMoveToBoard(respBoard, resp.row, resp.col, 'black');
const
respScore = this.evaluateBoard(respBoard);
if (respScore < minResponseScore)
{
    minResponseScore = respScore;
}
}
score -= minResponseScore * 0.4;
}

if (score > bestScore) {
bestScore = score;
bestMove = item.move;
}
}

this.makeMove(bestMove.row, bestMove.col, true);
this.aiThinking = false;
};

GoGame.prototype.getValidMovesFromBoard = function(board, color) {
const moves =[];
for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
if (!board[row][col] & & this.isValidMoveOnBoard(board, row, col, color)) {
moves.push({row, col});
}
}
}
return moves;
};

GoGame.prototype.isValidMoveOnBoard = function(board, row, col, player)
{
if (board[row][col]) return false;
const
testBoard = board.map(function(r)
{
return [...r];});
testBoard[row][col] = player;
const
opponent = player == = 'black' ? 'white': 'black';
this.removeCapturedFromBoard(testBoard, row, col, opponent);
return this.hasLiberties(testBoard, row, col);
};

GoGame.prototype.isBadMove = function(board, row, col, color)
{
const
opponent = color == = 'black' ? 'white': 'black';

const
testBoard = board.map(function(r)
{
return [...r];});
testBoard[row][col] = null;

let
selfLiberties = 0;
const
neighbors = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]];
for (const[nr, nc] of neighbors)
{
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE)
{
if (!testBoard[nr][nc]) selfLiberties++;
}
}

if (selfLiberties === 0) {
const group = this.getGroup(board, row, col, new Set());
if (this.countLibertiesForGroup(board, group) <= 2) {
return true;
}
}

return false;
};

GoGame.prototype.calculateInfluence = function(board, row, col, color)
{
let
influence = 0;
const
opponent = color == = 'black' ? 'white': 'black';

for (let dr = -3; dr <= 3; dr++) {
for (let dc = -3; dc <= 3; dc++) {
const nr = row + dr;
const nc = col + dc;
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
const dist = Math.abs(dr) + Math.abs(dc);
if (dist == = 0)
continue;
const
weight = (7 - dist) / 7;

if (board[nr][nc] === color) {
influence += weight * 2;
} else if (board[nr][nc] == = opponent) {
influence -= weight;
}
}
}
}

return influence;
};

GoGame.prototype.evaluateLocalPattern = function(board, row, col, color)
{
let
score = 0;
const
opponent = color == = 'black' ? 'white': 'black';

const
patterns = [
    {offset: [[-1, 0], [1, 0]], bonus: 15},
    {offset: [[0, -1], [0, 1]], bonus: 15},
    {offset: [[-1, -1], [-1, 1], [1, -1], [1, 1]], bonus: 8}
];

for (const pattern of patterns) {
    let ownCount = 0;
let emptyCount = 0;
for (const[dr, dc] of pattern.offset) {
const nr = row + dr;
const nc = col + dc;
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (board[nr][nc] == = color) ownCount++;
else if (!board[nr][nc]) emptyCount++;
}
}

if (ownCount >= 2) score += pattern.bonus;
if (ownCount == = 1 & & emptyCount >= 2) score += pattern.bonus * 0.5;
}

const
diagonal = [[-1, -1], [-1, 1], [1, -1], [1, 1]];
for (const[dr, dc] of diagonal) {
    const nr = row + dr;
const nc = col + dc;
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (board[nr][nc] == = color) {
score += 5;
}
}
}

return score;
};

GoGame.prototype.applyMoveToBoard = function(board, row, col, player)
{
board[row][col] = player;
const
opponent = player == = 'black' ? 'white': 'black';

let
captured = 0;
const
visited = new
Set();
const
neighbors = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]];

for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!visited.has(nr + ',' + nc) & & board[nr][nc] == = opponent) {
const group = this.getGroup(board, nr, nc, visited);
if (!this.groupHasLibertiesOnBoard(board, group)) {
for (const[r, c] of group) {
board[r][c] = null;
captured++;
}
}
}
}
}
return captured;
};

GoGame.prototype.countGroupLiberties = function(board, row, col)
{
const
visited = new
Set();
const
liberties = new
Set();
const
color = board[row][col];
if (!color) return 0;

const
stack = [[row, col]];
while (stack.length > 0) {
const[r, c] = stack.pop();
const key = r + ',' + c;
if (visited.has(key))
continue;

visited.add(key);
const
neighbors = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!board[nr][nc]) {
liberties.add(nr + ',' + nc);
} else if (board[nr][nc] == = color & & !visited.has(nr + ',' + nc)) {
stack.push([nr, nc]);
}
}
}
}
return liberties.size;
};

GoGame.prototype.findAtari = function(board, color)
{
const
atariMoves = [];
const
visited = new
Set();

for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
if (!visited.has(row + ',' + col) & & board[row][col] == = color) {
const group = this.getGroup(board, row, col, visited);
const liberties = this.countLibertiesForGroup(board, group);
if (liberties == = 1) {
const lib = this.getLibertyPositions(board, group);
for (const[lr, lc] of lib) {
if (!board[lr][lc] & & this.isValidMove(lr, lc, color)) {
atariMoves.push({row: lr, col: lc});
}
}
}
}
}
}
return atariMoves;
};

GoGame.prototype.countLibertiesForGroup = function(board, group)
{
const
liberties = new
Set();
for (const[row, col] of group) {
    const neighbors =[[row-1, col], [row+1, col], [row, col-1], [row, col+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!board[nr][nc]) {
liberties.add(nr + ',' + nc);
}
}
}
}
return liberties.size;
};

GoGame.prototype.getLibertyPositions = function(board, group)
{
const
liberties = [];
const
seen = new
Set();
for (const[row, col] of group) {
    const neighbors =[[row-1, col], [row+1, col], [row, col-1], [row, col+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!board[nr][nc] & & !seen.has(nr + ',' + nc)) {
seen.add(nr + ',' + nc);
liberties.push([nr, nc]);
}
}
}
}
return liberties;
};

GoGame.prototype.getSecondOrderLiberties = function(board, row, col)
{
const
liberties = new
Set();
const
firstOrder = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]];

for (const[r, c] of firstOrder) {
if (r >= 0 & & r < this.BOARD_SIZE & & c >= 0 & & c < this.BOARD_SIZE) {
if (!board[r][c]) {
const secondOrder =[[r-1, c], [r+1, c], [r, c-1], [r, c+1]];
for (const[sr, sc] of secondOrder) {
if (sr >= 0 & & sr < this.BOARD_SIZE & & sc >= 0 & & sc < this.BOARD_SIZE) {
if (!board[sr][sc] & & (sr != = row | | sc != = col)) {
liberties.add(sr + ',' + sc);
}
}
}
}
}
}
return Array.
from

(liberties);
};

GoGame.prototype.isEyeLike = function(board, row, col, color)
{
const
opponent = color == = 'black' ? 'white': 'black';

let
ownCount = 0;
let
emptyCount = 0;

const
neighbors = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1],
             [row - 1, col - 1], [row - 1, col + 1], [row + 1, col - 1], [row + 1, col + 1]];

for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (board[nr][nc] == = color) ownCount++;
else if (!board[nr][nc]) emptyCount++;
}
}

return ownCount >= 6 & & emptyCount <= 2;
};

GoGame.prototype.evaluateBoard = function(board)
{
let
score = 0;

const
visited = new
Set();
for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
if (!visited.has(row + ',' + col)) {
if (board[row][col] == = 'white') {
const group = this.getGroup(board, row, col, visited);
score += this.evaluateGroup(board, group, 'white');
} else if (board[row][col] == = 'black') {
const group = this.getGroup(board, row, col, visited);
score -= this.evaluateGroup(board, group, 'black');
}
}
}
}

score += this.evaluateTerritory(board);
return score;
};

GoGame.prototype.evaluateGroup = function(board, group, color)
{
let
score = 0;

score += group.length * 10;

const
liberties = this.countLibertiesForGroup(board, group);
if (liberties === 1) score -= 60;
else if (liberties == = 2) score -= 15;
else score += liberties * 5;

let
edgeBonus = 0;
for (const[row, col] of group) {
if (row === 0 | | row == = this.BOARD_SIZE - 1 | | col == = 0 | | col == = this.BOARD_SIZE - 1) {
edgeBonus++;
}
}
score -= edgeBonus * 3;

return score;
};

GoGame.prototype.evaluateTerritory = function(board)
{
let
score = 0;
const
visited = new
Set();

for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
if (!visited.has(row + ',' + col) & & !board[row][col]) {
const region = this.getEmptyRegion(board, row, col, visited);
const owner = this.identifyRegionOwner(board, region);
if (owner == = 'white') {
score += region.length * 2;
} else if (owner == = 'black') {
score -= region.length * 2;
}
}
}
}
return score;
};

GoGame.prototype.getEmptyRegion = function(board, row, col, visited)
{
const
region = [];
const
stack = [[row, col]];

while (stack.length > 0) {
const[r, c] = stack.pop();
const key = r + ',' + c;
if (visited.has(key))
continue;
if (board[r][c]) continue;

visited.add(key);
region.push([r, c]);

const
neighbors = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!visited.has(nr + ',' + nc) & & !board[nr][nc]) {
stack.push([nr, nc]);
}
}
}
}
return region;
};

GoGame.prototype.identifyRegionOwner = function(board, region)
{
let
whiteCount = 0;
let
blackCount = 0;
const
seen = new
Set();

for (const[row, col] of region) {
    const neighbors =[[row-1, col], [row+1, col], [row, col-1], [row, col+1]];
for (const[nr, nc] of neighbors) {
if (nr >= 0 & & nr < this.BOARD_SIZE & & nc >= 0 & & nc < this.BOARD_SIZE) {
if (!seen.has(nr + ',' + nc)) {
seen.add(nr + ',' + nc);
if (board[nr][nc] == = 'white') whiteCount++;
else if (board[nr][nc] == = 'black') blackCount++;
}
}
}
}

if (whiteCount > 0 & & blackCount === 0) return 'white';
if (blackCount > 0 & & whiteCount === 0) return 'black';
return null;
};

GoGame.prototype.getValidMoves = function(color)
{
const
moves = [];

for (let row = 0; row < this.BOARD_SIZE; row++) {
for (let col = 0; col < this.BOARD_SIZE; col++) {
if (!this.board[row][col] & & this.isValidMove(row, col, color)) {
moves.push({row, col});
}
}
}

return moves;
};

GoGame.prototype.undo = function()
{
if (this.history.length === 0 | | this.aiThinking) return;

const
last = this.history.pop();
if (last.pass) {
this.currentPlayer = last.player;
} else {
this.board = last.prevBoard;
this.captures = last.prevCaptures;
this.currentPlayer = last.player;
}

this.gameOver = false;
this.renderBoard();
};

GoGame.prototype.restart = function()
{
this.board = Array(this.BOARD_SIZE).fill(null).map(function()
{
return Array(this.BOARD_SIZE).fill(null);}.bind(this));
this.currentPlayer = 'black';
this.captures = {black: 0, white: 0};
this.history = [];
this.gameOver = false;
this.aiThinking = false;
this.lastMove = null;
this.renderBoard();
};

document.addEventListener('DOMContentLoaded', function()
{
    new
GoGame();
});
< / script >
    < / body >
        < / html >
