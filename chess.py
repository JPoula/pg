from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Inicializuje šachovou figurku.
        
        :param color: Barva figurky ('white' nebo 'black').
        :param position: Aktuální pozice na šachovnici jako tuple (row, col).
        """
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Vrací všechny možné pohyby figurky.
        Musí být implementováno v podtřídách.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        pass

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_postion):
        self.__position = new_postion

    def __str__(self):
        return f'Piece({self.color}) at position {self.position}'


class Pawn(Piece):
    def possible_moves(self):
        """
        Vrací možný tah pěšáka (jen o jedno pole vpřed, bez braní figurek).
        Bílý pěšák zvyšuje číslo řádku, černý ho snižuje.

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        if self.color == 'white':
            move = (row + 1, col)
        else:
            move = (row - 1, col)

        final_moves = []
        if self.is_position_on_board(move):
            final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Pawn({self.color}) at position {self.position}'


class Knight(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy jezdce.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Knight({self.color}) at position {self.position}'


class Bishop(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy střelce (diagonály).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        final_moves = []
        for row_step, col_step in directions:
            # figurka se může posunout o 1 až 7 polí v jednom směru
            for distance in range(1, 8):
                move = (row + row_step * distance, col + col_step * distance)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Bishop({self.color}) at position {self.position}'


class Rook(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy věže (řádek a sloupec).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        final_moves = []
        for row_step, col_step in directions:
            # figurka se může posunout o 1 až 7 polí v jednom směru
            for distance in range(1, 8):
                move = (row + row_step * distance, col + col_step * distance)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Rook({self.color}) at position {self.position}'


class Queen(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy dámy (řádek, sloupec a diagonály).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]
        final_moves = []
        for row_step, col_step in directions:
            # figurka se může posunout o 1 až 7 polí v jednom směru
            for distance in range(1, 8):
                move = (row + row_step * distance, col + col_step * distance)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Queen({self.color}) at position {self.position}'


class King(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy krále (o jedno pole kterýmkoli směrem).

        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]
        final_moves = []
        for row_step, col_step in directions:
            move = (row + row_step, col + col_step)
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'King({self.color}) at position {self.position}'


if __name__ == "__main__":
    piece = Knight("black", (1, 2))
    print(piece)
    print(piece.possible_moves())
