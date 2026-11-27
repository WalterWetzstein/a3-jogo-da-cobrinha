const { test } = require('node:test');
const assert = require('node:assert/strict');
const SnakeGame = require('../docs/engine.js');
test('movimento atravessa a borda e não aceita o sentido oposto', () => {
  const game = new SnakeGame();
  game.status = 'running';
  game.snake = [[31, 5]];
  game.food = [10, 10];
  game.turn('left');
  game.step();
  assert.deepEqual(game.snake, [[0, 5]]);
  game.turn('up');
  game.step();
  assert.deepEqual(game.snake, [[0, 4]]);
});
test('comer aumenta o corpo e gera alimento em célula livre', () => {
  const game = new SnakeGame(32, 18, () => 0);
  game.status = 'running';
  game.food = [17, 9];
  game.step();
  assert.equal(game.score, 1);
  assert.equal(game.snake.length, 2);
  assert.ok(!game.snake.some(pos => String(pos) === String(game.food)));
});
test('colisão com o corpo encerra a rodada', () => {
  const game = new SnakeGame();
  game.status = 'running';
  game.snake = [[1, 1], [1, 2], [2, 2], [2, 1], [3, 1]];
  game.food = [0, 0];
  game.step();
  assert.equal(game.status, 'over');
});
test('entrar na célula que a cauda deixa é permitido', () => {
  const game = new SnakeGame();
  game.status = 'running';
  game.snake = [[1, 1], [1, 2], [2, 2], [2, 1]];
  game.food = [0, 0];
  game.step();
  assert.equal(game.status, 'running');
  assert.deepEqual(game.snake[0], [2, 1]);
});
test('tabuleiro cheio resulta em vitória sem laço de sorteio', () => {
  const game = new SnakeGame(2, 1, () => 0);
  game.status = 'running';
  game.food = [0, 0];
  game.step();
  assert.equal(game.status, 'won');
  assert.equal(game.food, null);
});
test('pausa impede movimento e reinício limpa o estado', () => {
  const game = new SnakeGame();
  game.status = 'paused';
  const head = [...game.snake[0]];
  game.step();
  assert.deepEqual(game.snake[0], head);
  game.score = 10;
  game.reset();
  assert.equal(game.score, 0);
  assert.equal(game.status, 'ready');
  assert.equal(game.snake.length, 1);
});
