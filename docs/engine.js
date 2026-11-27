(function (root) {
  'use strict';
  const vectors = { right: [1, 0], left: [-1, 0], up: [0, -1], down: [0, 1] };
  const opposite = { right: 'left', left: 'right', up: 'down', down: 'up' };
  class SnakeGame {
    constructor(columns = 32, rows = 18, random = Math.random) {
      this.columns = columns;
      this.rows = rows;
      this.random = random;
      this.reset();
    }
    reset() {
      this.snake = [[Math.floor(this.columns / 2), Math.floor(this.rows / 2)]];
      this.direction = 'right';
      this.nextDirection = 'right';
      this.score = 0;
      this.status = 'ready';
      this.food = this.createFood();
    }
    createFood() {
      const occupied = new Set(this.snake.map(([x, y]) => `${x},${y}`));
      const free = [];
      for (let y = 0; y < this.rows; y++) {
        for (let x = 0; x < this.columns; x++) {
          if (!occupied.has(`${x},${y}`)) free.push([x, y]);
        }
      }
      return free.length ? free[Math.floor(this.random() * free.length)] : null;
    }
    turn(direction) {
      if (vectors[direction] && direction !== opposite[this.direction]) this.nextDirection = direction;
    }
    step() {
      if (this.status !== 'running') return;
      this.direction = this.nextDirection;
      const [dx, dy] = vectors[this.direction];
      const [x, y] = this.snake[0];
      const head = [(x + dx + this.columns) % this.columns, (y + dy + this.rows) % this.rows];
      const eating = this.food && head[0] === this.food[0] && head[1] === this.food[1];
      const body = eating ? this.snake : this.snake.slice(0, -1);
      if (body.some(([bx, by]) => bx === head[0] && by === head[1])) {
        this.status = 'over';
        return;
      }
      this.snake.unshift(head);
      if (eating) {
        this.score++;
        this.food = this.createFood();
        if (!this.food) this.status = 'won';
      } else this.snake.pop();
    }
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = SnakeGame;
  else root.SnakeGame = SnakeGame;
})(typeof globalThis !== 'undefined' ? globalThis : this);
