from textual.app import App
from textual.widgets import Button, Label, Header
from textual.containers import Vertical
from textual.reactive import reactive

class TicTacToe(App):
    CSS_PATH = "style.tcss"
    TITLE = "TICTACTOE"
    def __init__(self):
        super().__init__()
        self.cells = []
        self.current_turn = "X"
        self.initialize_board()
        self.move_count = 0
        self.max_moves = 9
    
    def compose(self):
        yield Header()
        yield Label(self.current_turn, id="Display")
        for i in range(3):
            for j in range(3):
                yield Button("", id=f"_{i}_{j}")

        yield Button("Reset Board", id="reset")
        yield Button("Quit game", id="quit")

    def on_mount(self):
        self.theme = "nord"
    
    def initialize_board(self) -> None:
        self.cells = []
        for row_index in range(3):
            self.cells.append([" "] * 3)

    def check_win(self) -> bool:
        if self.check_rows() or self.check_columns() or self.check_diagonals():
            screen = self.query_one("#Display")
            screen.update(f"Game over, the player with symbol {self.current_turn} has won.")
            return True
        return False

    def check_rows(self) -> bool:
        for row_index in range(3):
            comparison_element = self.cells[row_index][0]
            if comparison_element != " ":
                won = True
                for col_index in range(3):
                    if self.cells[row_index][col_index] != comparison_element:
                        won = False
                        break
                
                if won:
                    return True
        return False

    def check_columns(self) -> bool:
        for col_index in range(3):
            comparison_element = self.cells[0][col_index]
            if comparison_element != " ":
                won = True
                for symbol in range(3):
                    if self.cells[symbol][col_index] != comparison_element:
                        won = False
                        break
                if won:
                    return True
                
        return False

    def check_diagonals(self) -> bool:
        comparison_element = self.cells[0][0]
        won = False
        if comparison_element != " ":
            won = True
            for i in range(3):
                if comparison_element != self.cells[i][i]:
                    won = False
                    break
        if won:
            return True
            
        comparison_element = self.cells[0][3 - 1]
        if comparison_element != " ":
            won = True
            for i in range(3):
                if comparison_element != self.cells[i][3 - 1 - i]:
                    won = False
                    break
        if won:
            return True

        return False

    def check_draw(self) -> None:
        if self.move_count == self.max_moves:
            screen = self.query_one("#Display")
            screen.update("Grid full, the game ended in a draw.")

    def switch_turn(self) -> None:
        if self.current_turn == "X":
            self.current_turn = "O"
        else:
            self.current_turn = "X"

    def reset_game(self):
        self.initialize_board()
        self.current_turn = "X"
        self.move_count = 0
        self.query_one("#Display").update(self.current_turn)

        for button in self.query(Button):
            if button.id.startswith("_"):
                button.label = ""
                button.disabled = False

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "reset":
            self.reset_game()
        elif event.button.id == "quit":
            self.exit()
        elif event.button.label == "":
            event.button.label = self.current_turn
            index_list = event.button.id.strip("_").split("_")
            self.cells[int(index_list[0])][int(index_list[1])] = self.current_turn
            event.button.disabled = True

            self.move_count += 1
            if self.check_win(): 
                for button in self.query(Button):
                    if button.id.startswith("_"):   
                        button.disabled = True
            else:
                self.check_draw()
            self.switch_turn()
        else:
            screen = self.query_one("#Display")
            screen.update(f"{self.current_turn}: Select another cell")

if __name__ == "__main__":
    app = TicTacToe()
    app.run()