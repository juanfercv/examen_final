from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <html>
        <head>
            <title>🎮 Juego del Gato</title>
            <style>
                body { 
                    background: linear-gradient(135deg, #ff9a9e, #fad0c4); 
                    font-family: 'Comic Sans MS', cursive, sans-serif; 
                    text-align: center; 
                    margin-top: 50px;
                    color: #222;
                }
                h1 { 
                    color: #fff; 
                    text-shadow: 2px 2px 4px #000; 
                    font-size: 2.5em;
                }
                #board {
                    display: grid;
                    grid-template-columns: repeat(3, 120px);
                    grid-template-rows: repeat(3, 120px);
                    gap: 10px;
                    justify-content: center;
                    margin-top: 30px;
                }
                .cell {
                    background: #fff;
                    border-radius: 15px;
                    border: 3px solid #ff6f61;
                    font-size: 2.5em;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    cursor: pointer;
                    transition: transform 0.2s, background 0.3s;
                }
                .cell:hover {
                    transform: scale(1.1);
                    background: #ffe0e0;
                }
                #status {
                    margin-top: 25px;
                    font-size: 20px;
                    font-weight: bold;
                    color: #fff;
                    text-shadow: 1px 1px 3px #000;
                }
                button {
                    margin-top: 20px;
                    padding: 12px 25px;
                    font-size: 18px;
                    background: #ff6f61;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    cursor: pointer;
                    transition: background 0.3s;
                }
                button:hover {
                    background: #ff3b2e;
                }
            </style>
        </head>
        <body>
            <h1>✨ Bienvenido Juan Fernando Cuaspud Velasco ✨</h1>
            <p>¡Prepárate para jugar al clásico <b>Juego del Gato</b> con estilo!</p>

            <div id="board"></div>
            <div id="status">Turno de X</div>
            <button onclick="resetGame()">🔄 Reiniciar</button>

            <script>
                let board = ["", "", "", "", "", "", "", "", ""];
                let currentPlayer = "X";
                let gameActive = true;

                const boardElement = document.getElementById("board");
                const statusElement = document.getElementById("status");

                function renderBoard() {
                    boardElement.innerHTML = "";
                    board.forEach((cell, index) => {
                        const cellElement = document.createElement("div");
                        cellElement.classList.add("cell");
                        cellElement.textContent = cell;
                        cellElement.addEventListener("click", () => makeMove(index));
                        boardElement.appendChild(cellElement);
                    });
                }

                function makeMove(index) {
                    if (board[index] === "" && gameActive) {
                        board[index] = currentPlayer;
                        if (checkWinner()) {
                            statusElement.textContent = "🎉 ¡Ganó " + currentPlayer + "!";
                            gameActive = false;
                        } else if (board.every(cell => cell !== "")) {
                            statusElement.textContent = "🤝 ¡Empate!";
                            gameActive = false;
                        } else {
                            currentPlayer = currentPlayer === "X" ? "O" : "X";
                            statusElement.textContent = "Turno de " + currentPlayer;
                        }
                        renderBoard();
                    }
                }

                function checkWinner() {
                    const winPatterns = [
                        [0,1,2],[3,4,5],[6,7,8], 
                        [0,3,6],[1,4,7],[2,5,8], 
                        [0,4,8],[2,4,6]          
                    ];
                    return winPatterns.some(pattern => 
                        pattern.every(index => board[index] === currentPlayer)
                    );
                }

                function resetGame() {
                    board = ["", "", "", "", "", "", "", "", ""];
                    currentPlayer = "X";
                    gameActive = true;
                    statusElement.textContent = "Turno de X";
                    renderBoard();
                }

                renderBoard();
            </script>
        </body>
    </html>
    """




if __name__ == '__main__':
    app.run(host='0.0.0.0', port=2407)