# Game of Life

According to Wikipedia:

> **The Game of Life**, also known simply as *Life*, is a cellular automaton devised by the British mathematician **John Horton Conway** in **1970**.

---

## Problem Description

The board consists of an **m × n grid** of cells. Each cell has two possible states:

- **Live** → `1`
- **Dead** → `0`

Each cell interacts with its **eight neighbors** (horizontal, vertical, and diagonal) using the following rules:

1. Any live cell with fewer than two live neighbors dies (under-population).
2. Any live cell with two or three live neighbors lives on to the next generation.
3. Any live cell with more than three live neighbors dies (over-population).
4. Any dead cell with exactly three live neighbors becomes a live cell (reproduction).

All updates happen **simultaneously**.

---

## Task

Given the current state of the board, update the board **in-place** to reflect its next state.

> No return value is required.

---

## Example 1

![Example 1](https://assets.leetcode.com/uploads/2020/12/26/grid1.jpg)

### Input
```text
board = [
          [0,1,0],
          [0,0,1],
          [1,1,1],
          [0,0,0]
        ]

Output: [
          [0,0,0],
          [1,0,1],
          [0,1,1],
          [0,1,0]
        ]
