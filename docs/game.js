'use strict';
const game = new SnakeGame();
const canvas = document.querySelector('#game');
const ctx = canvas.getContext('2d');
const overlay = document.querySelector('#overlay');
const pauseButton = document.querySelector('#pause');
const startButton = document.querySelector('#start');
let best = 0;
try { best = Number(localStorage.getItem('a3-snake-best')) || 0; } catch {}
let previous = 0;
let elapsed = 0;
let touchStart = null;
function update() {
  document.querySelector('#score').textContent = game.score;
  if (game.score > best) {
    best = game.score;
    try { localStorage.setItem('a3-snake-best', String(best)); } catch {}
  }
  document.querySelector('#best').textContent = best;
  const labels = {
    ready: ['Vamos jogar?', 'Pegue a comida vermelha e evite o próprio corpo. Nas bordas, você aparece do outro lado.', 'Começar jogo'],
    paused: ['Uma pausa.', 'Seu jogo está guardado. Continue quando quiser.', 'Continuar'],
    over: ['Fim de jogo!', `Você fez ${game.score} ponto${game.score === 1 ? '' : 's'}. Que tal mais uma rodada?`, 'Jogar de novo'],
    won: ['Você venceu!', 'A cobra ocupou todo o tabuleiro. Parabéns!', 'Jogar de novo']
  };
  overlay.hidden = game.status === 'running';
  if (!overlay.hidden) {
    const [title, description, action] = labels[game.status];
    document.querySelector('#message').textContent = title;
    document.querySelector('#description').textContent = description;
    startButton.textContent = action;
    document.querySelector('#status').textContent = title + ' ' + description;
  }
  pauseButton.disabled = !['running', 'paused'].includes(game.status);
  pauseButton.textContent = game.status === 'paused' ? 'Continuar' : 'Pausar';
}
function draw() {
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  if (game.food) {
    ctx.fillStyle = '#dc1e1e';
    ctx.beginPath();
    ctx.arc(game.food[0] * 40 + 20, game.food[1] * 40 + 20, 13, 0, Math.PI * 2);
    ctx.fill();
  }
  game.snake.forEach(([x, y], i) => {
    ctx.fillStyle = i === 0 ? '#006b29' : '#008000';
    ctx.fillRect(x * 40, y * 40, 40, 40);
  });
}
function start() {
  if (game.status !== 'paused') game.reset();
  game.status = 'running';
  elapsed = 0;
  update();
  draw();
  startButton.blur();
}
function togglePause() {
  if (!['running', 'paused'].includes(game.status)) return;
  game.status = game.status === 'running' ? 'paused' : 'running';
  elapsed = 0;
  update();
}
function turn(direction) {
  if (game.status === 'ready') start();
  if (game.status === 'running') game.turn(direction);
}
startButton.addEventListener('click', start);
pauseButton.addEventListener('click', togglePause);
document.querySelector('#restart').addEventListener('click', () => {
  game.reset();
  elapsed = 0;
  update();
  draw();
});
const keys = { ArrowUp: 'up', w: 'up', ArrowDown: 'down', s: 'down', ArrowLeft: 'left', a: 'left', ArrowRight: 'right', d: 'right' };
document.addEventListener('keydown', event => {
  const key = event.key.length === 1 ? event.key.toLowerCase() : event.key;
  if (keys[key]) {
    event.preventDefault();
    turn(keys[key]);
  } else if (event.code === 'Space' && event.target.tagName !== 'BUTTON' && event.target.tagName !== 'A') {
    event.preventDefault();
    if (['ready', 'over', 'won'].includes(game.status)) start();
    else togglePause();
  } else if (event.key === 'Escape' && game.status === 'running') togglePause();
});
document.querySelectorAll('[data-direction]').forEach(button => {
  button.addEventListener('pointerdown', event => {
    event.preventDefault();
    turn(button.dataset.direction);
  });
});
const board = document.querySelector('#board');
board.addEventListener('touchstart', event => {
  const touch = event.changedTouches[0];
  touchStart = [touch.clientX, touch.clientY];
}, { passive: true });
board.addEventListener('touchend', event => {
  if (!touchStart || game.status !== 'running') return;
  const touch = event.changedTouches[0];
  const dx = touch.clientX - touchStart[0];
  const dy = touch.clientY - touchStart[1];
  touchStart = null;
  if (Math.max(Math.abs(dx), Math.abs(dy)) < 15) return;
  turn(Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'right' : 'left') : (dy > 0 ? 'down' : 'up'));
}, { passive: true });
document.addEventListener('visibilitychange', () => {
  if (document.hidden && game.status === 'running') togglePause();
});
function frame(time) {
  const dt = previous ? Math.min(time - previous, 250) : 0;
  previous = time;
  if (game.status === 'running') {
    elapsed += dt;
    while (elapsed >= 100 && game.status === 'running') {
      elapsed -= 100;
      game.step();
      update();
    }
    draw();
  }
  requestAnimationFrame(frame);
}
update();
draw();
requestAnimationFrame(frame);
